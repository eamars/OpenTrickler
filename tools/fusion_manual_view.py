"""Render one assembly-manual view inside Fusion 360 (runs in Fusion's Python, through the Fusion MCP).

Called from a wrapper sent with fusion_mcp_execute (featureType "script"):

    import sys, importlib
    sys.path.insert(0, r'C:/workspace/OpenTrickler/tools')
    import fusion_manual_view as fmv; importlib.reload(fmv)
    def run(_context: str):
        fmv.render(r'<views json>', '<view name>', r'<raw png out>')

One call sets the view up, writes the PNG and puts the design back as it was, in a finally block,
so a failed render leaves nothing behind. The document still shows as modified (visibility was
toggled); it is never saved.
"""
import json

import adsk.core
import adsk.fusion

DESIGN_WS = 'FusionSolidEnvironment'
GROUP_ID = 'manual_view_explode'


def _design(app):
    return adsk.fusion.Design.cast(app.activeDocument.products.itemByProductType('DesignProductType'))


def _matches(occ, patterns):
    return any(p in occ.fullPathName for p in patterns)


def render(views_path, name, out_png):
    with open(views_path, encoding='utf-8') as f:
        spec = json.load(f)
    view = next(v for v in spec['views'] if v['name'] == name)
    width, height = spec.get('size', [1920, 1440])

    app = adsk.core.Application.get()
    ui = app.userInterface
    design = _design(app)
    root = design.rootComponent
    vp = app.activeViewport

    # --- remember everything we touch
    ws0 = ui.activeWorkspace.id
    style0 = vp.visualStyle
    c = vp.camera
    cam0 = (c.eye, c.target, c.upVector, c.viewExtents, c.cameraType)
    vis0 = {o.fullPathName: o.isLightBulbOn for o in root.allOccurrences}
    joints0 = {}
    for i in range(design.allComponents.count):
        comp = design.allComponents.item(i)
        joints0[comp.id] = comp.isJointsFolderLightBulbOn

    try:
        # The Animation workspace draws from its storyboard and ignores API visibility changes.
        ui.workspaces.itemById(DESIGN_WS).activate()
        vp = app.activeViewport  # a workspace switch gives a new viewport; the old one renders blank
        for i in range(design.allComponents.count):
            design.allComponents.item(i).isJointsFolderLightBulbOn = False

        show = view['show']
        missing = [p for p in show if not any(p in o.fullPathName for o in root.allOccurrences)]
        if missing:
            raise ValueError(f'show patterns match nothing: {missing}')
        # Keep every occurrence under a "show" match, and its ancestors (a hidden parent hides all).
        shown = {o.fullPathName for o in root.allOccurrences
                 if _matches(o, show) and not _matches(o, view.get('hide', []))}
        keep = set(shown)
        for p in shown:
            parts = p.split('+')
            keep.update('+'.join(parts[:i]) for i in range(1, len(parts)))
        for o in root.allOccurrences:
            want = o.fullPathName in keep
            if o.isLightBulbOn != want:
                o.isLightBulbOn = want

        # Exploded parts: joints snap moved occurrences back, so hide the real part and draw a
        # temporary copy at the offset (custom graphics; not part of the design).
        for i in range(root.customGraphicsGroups.count - 1, -1, -1):
            if root.customGraphicsGroups.item(i).id == GROUP_ID:
                root.customGraphicsGroups.item(i).deleteMe()
        grp = root.customGraphicsGroups.add()
        grp.id = GROUP_ID
        tbm = adsk.fusion.TemporaryBRepManager.get()
        highlight = view.get('highlight', [])
        to_select = []
        moved = set()
        for move in view.get('explode', []):
            dx, dy, dz = (v / 10 for v in move['offset_mm'])  # API units are cm
            hits = [o for o in root.allOccurrences
                    if move['match'] in o.fullPathName and o.childOccurrences.count == 0
                    and o.fullPathName in shown]
            if not hits:
                raise ValueError(f"explode match finds nothing: {move['match']}")
            for o in hits:
                m = o.transform2
                t = m.translation
                t.x += dx; t.y += dy; t.z += dz
                m.translation = t
                for b in range(o.component.bRepBodies.count):
                    body = o.component.bRepBodies.item(b)
                    if not body.isLightBulbOn:
                        continue
                    cg = grp.addBRepBody(tbm.copy(body))
                    cg.transform = m
                    if _matches(o, highlight):
                        to_select.append(cg)
                o.isLightBulbOn = False
                moved.add(o.fullPathName)
        # Highlighted parts that were not exploded are selected in place.
        for o in root.allOccurrences:
            if o.fullPathName not in moved and o.isVisible and o.childOccurrences.count == 0 \
                    and _matches(o, highlight):
                to_select.append(o)

        vp.visualStyle = adsk.core.VisualStyles.WireframeWithVisibleEdgesOnlyVisualStyle
        cv = view['camera']
        cam = vp.camera
        tgt = adsk.core.Point3D.create(*(v / 10 for v in cv['target_mm']))
        d = adsk.core.Vector3D.create(*cv['direction'])
        d.normalize()
        d.scaleBy(150)
        eye = tgt.copy()
        eye.translateBy(d)
        cam.target = tgt
        cam.eye = eye
        cam.upVector = adsk.core.Vector3D.create(*cv.get('up', [0, 0, 1]))
        cam.cameraType = adsk.core.CameraTypes.OrthographicCameraType
        cam.isFitView = False
        cam.viewExtents = cv['extents']
        vp.camera = cam

        # The blue is Fusion's selection highlight, as in the hand-made manual.
        sel = ui.activeSelections
        sel.clear()
        for e in to_select:
            sel.add(e)
        vp.refresh()
        if not vp.saveAsImageFile(out_png, width, height):
            raise RuntimeError('saveAsImageFile failed')
        print(f'{name}: {len(moved)} exploded, {len(to_select)} highlighted -> {out_png}')
    finally:
        ui.activeSelections.clear()
        for i in range(root.customGraphicsGroups.count - 1, -1, -1):
            if root.customGraphicsGroups.item(i).id == GROUP_ID:
                root.customGraphicsGroups.item(i).deleteMe()
        for o in sorted(root.allOccurrences, key=lambda o: o.fullPathName.count('+')):
            want = vis0.get(o.fullPathName)
            if want is not None and o.isLightBulbOn != want:
                o.isLightBulbOn = want
        for i in range(design.allComponents.count):
            comp = design.allComponents.item(i)
            want = joints0.get(comp.id)
            if want is not None and comp.isJointsFolderLightBulbOn != want:
                comp.isJointsFolderLightBulbOn = want
        ui.workspaces.itemById(ws0).activate()
        vp = app.activeViewport
        vp.visualStyle = style0
        cam = vp.camera
        cam.eye, cam.target, cam.upVector, cam.viewExtents, cam.cameraType = cam0
        cam.isFitView = False
        vp.camera = cam
        vp.refresh()
        now = {o.fullPathName: o.isLightBulbOn for o in root.allOccurrences}
        bad = [p for p, v in vis0.items() if now.get(p, v) != v]
        print(f'restored: workspace {ws0}, visibility mismatches {len(bad)}')
