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

The unit of a view is the body, named by its path: the occurrence's fullPathName, then '+', then
the body name (a body of the root component is just its name). tree() prints those paths.
"""
import json
import re

import adsk.core
import adsk.fusion

DESIGN_WS = 'FusionSolidEnvironment'
GROUP_ID = 'manual_view_explode'
FIT = 0.7  # share of the picture the drawing may fill when the camera is fitted


def _design(app):
    return adsk.fusion.Design.cast(app.activeDocument.products.itemByProductType('DesignProductType'))


def _hit(path, patterns):
    """A pattern is a substring of the path; one ending in a number does not match a longer number
    (':1' is not ':10'). A leading '^' ties it to the start of the path, to name a part at the root
    whose name also occurs deeper down."""
    return any(re.search(('^' + re.escape(p[1:]) if p.startswith('^') else re.escape(p)) + r'(?!\d)',
                         path) for p in patterns)


def _occs(root):
    """Every occurrence with a path that names it alone. Fusion allows two occurrences of one
    name under one parent (the owner has two "M3x8 SHCS v1:1"); the second gets '#2', and so on."""
    count, out = {}, []
    for o in root.allOccurrences:
        p = o.fullPathName
        count[p] = count.get(p, 0) + 1
        out.append((o, p if count[p] == 1 else f'{p}#{count[p]}'))
    return out


def _bodies(root, occs=None):
    """Every body of the design: (occurrence or None for the root, native body, path, visible now,
    occurrence path)."""
    out = [(None, b, b.name, b.isLightBulbOn, None) for b in root.bRepBodies]
    for o, key in occs or _occs(root):
        seen = o.isVisible
        for b in o.component.bRepBodies:
            out.append((o, b, key + '+' + b.name, seen and b.isLightBulbOn, key))
    return out


def tree(under='', depth=3):
    """Print the body paths below a path substring, to write a view from (read-only)."""
    root = _design(adsk.core.Application.get()).rootComponent
    for o, b, path, seen, _ in _bodies(root):
        if under in path and path.count('+') <= depth:
            bb = (o.bRepBodies.itemByName(b.name) if o else b).boundingBox
            box = [round(v * 10) for v in (*bb.minPoint.asArray(), *bb.maxPoint.asArray())]
            print(path, '' if seen else '[hidden]', box)


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _unit(a):
    n = _dot(a, a) ** 0.5
    return tuple(v / n for v in a)


def _corners_mm(body, matrix):
    """The 8 corners of a native body's box, placed by its occurrence matrix, in mm."""
    lo, hi = body.boundingBox.minPoint, body.boundingBox.maxPoint
    out = []
    for x in (lo.x, hi.x):
        for y in (lo.y, hi.y):
            for z in (lo.z, hi.z):
                p = adsk.core.Point3D.create(x, y, z)
                p.transformBy(matrix)
                out.append((p.x * 10, p.y * 10, p.z * 10))
    return out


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
    occs = _occs(root)
    vis0 = {key: o.isLightBulbOn for o, key in occs}
    rootvis0 = [(b, b.isLightBulbOn) for b in root.bRepBodies]
    bodyvis0 = []          # the bodies of every component below the root
    for i in range(design.allComponents.count):
        comp = design.allComponents.item(i)
        if comp != root:
            bodyvis0 += [(b, b.isLightBulbOn) for b in comp.bRepBodies]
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

        # --- which bodies this view draws, and where
        show, hide = view['show'], view.get('hide', [])
        explode, highlight = view.get('explode', []), view.get('highlight', [])
        bodies = _bodies(root, occs)
        # A view never shows what the owner has hidden in the design (alternative parts).
        wanted = [(o, b, path, key) for o, b, path, seen, key in bodies
                  if seen and _hit(path, show) and not _hit(path, hide)]
        for kind, patterns in (('show', show), ('highlight', highlight),
                               ('explode', [e['match'] for e in explode])):
            for p in patterns:
                if not any(_hit(w[2], [p]) for w in wanted):
                    known = any(_hit(x[2], [p]) for x in bodies)
                    raise ValueError(f'{kind} pattern "{p}" matches ' + (
                        'only bodies that are hidden in the design or left out of this view'
                        if known else 'nothing'))

        def offset_of(path):
            for e in explode:
                if _hit(path, [e['match']]):
                    return e['offset_mm']
            return None

        # Fusion itself draws every body that stays in place: the bodies a view leaves out are
        # switched off one by one. Only a part that is pulled apart is drawn as a temporary copy
        # (custom graphics; not part of the design), because joints snap a moved occurrence
        # back. A body's light bulb belongs to its component, so two occurrences of one
        # component that keep different bodies cannot both be drawn that way; those are
        # switched off and drawn as copies too.
        in_place = {}
        for o, b, path, key in wanted:
            if o and offset_of(path) is None:
                in_place.setdefault(key, set()).add(b.name)
        used = set()            # occurrences with something in place at or below them
        for key in in_place:
            parts = key.split('+')
            used.update('+'.join(parts[:i]) for i in range(1, len(parts) + 1))
        by_comp = {}
        for o, key in occs:
            if key in used:
                by_comp.setdefault((o.component.id, o.component.name), []).append((o, key))
        split, body_on = [], {}
        for same in by_comp.values():
            comp = same[0][0].component
            keeps = [in_place.get(key, set()) for o, key in same]
            if all(k == keeps[0] for k in keeps):
                for b in comp.bRepBodies:
                    body_on[b.entityToken] = (b, b.name in keeps[0])
            else:
                lit_now = {b.name for b in comp.bRepBodies if b.isLightBulbOn}
                split += [key for (o, key), k in zip(same, keeps) if k != lit_now]

        def copied(key, path):
            if offset_of(path) is not None:
                return True
            return key is not None and any((key + '+').startswith(s + '+') for s in split)

        lit = set()
        for o, b, path, key in wanted:
            if o and not copied(key, path):
                parts = key.split('+')
                lit.update('+'.join(parts[:i]) for i in range(1, len(parts) + 1))

        for i in range(root.customGraphicsGroups.count - 1, -1, -1):
            if root.customGraphicsGroups.item(i).id == GROUP_ID:
                root.customGraphicsGroups.item(i).deleteMe()
        grp = root.customGraphicsGroups.add()
        grp.id = GROUP_ID
        tbm = adsk.fusion.TemporaryBRepManager.get()
        to_select, corners, marks, n_copies = [], [], {}, 0
        for o, b, path, key in wanted:
            m = o.transform2 if o else adsk.core.Matrix3D.create()
            off = offset_of(path)
            if off:
                t = m.translation
                t.x += off[0] / 10; t.y += off[1] / 10; t.z += off[2] / 10  # API units are cm
                m.translation = t
            entity = (o.bRepBodies.itemByName(b.name) if o else b)
            if copied(key, path):
                if view.get('style') == 'shaded':
                    # A copy has no edges and not the part's own look; the owner reads it as a
                    # rendered image. A shaded picture is the viewport's drawing of the model.
                    raise ValueError(f'shaded view "{name}" would draw {path} as a copy; '
                                     'a shaded view cannot pull parts apart')
                entity = grp.addBRepBody(tbm.copy(b))
                entity.transform = m
                n_copies += 1
            pts = _corners_mm(b, m)
            corners += pts
            for p in highlight:
                if _hit(path, [p]):
                    marks.setdefault(p, []).extend(pts)
                    to_select.append(entity)
        keep_root = {b.name for o, b, path, key in wanted if o is None and not copied(key, path)}
        for b, _ in rootvis0:
            if b.isLightBulbOn != (b.name in keep_root):
                b.isLightBulbOn = b.name in keep_root
        for o, key in occs:
            want = key in lit
            if o.isLightBulbOn != want:
                o.isLightBulbOn = want
        for b, want in body_on.values():
            if b.isLightBulbOn != want:
                b.isLightBulbOn = want

        # --- camera: orthographic, fitted to what is drawn unless the view pins it
        cv = view['camera']
        d = _unit(cv['direction'])                      # from target to eye
        right = _unit(_cross(cv.get('up', [0, 0, 1]), d))
        up = _cross(d, right)
        xs = [_dot(p, right) for p in corners]
        ys = [_dot(p, up) for p in corners]
        zs = [_dot(p, d) for p in corners]
        mid = ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, (min(zs) + max(zs)) / 2)
        target = cv.get('target_mm') or [right[i] * mid[0] + up[i] * mid[1] + d[i] * mid[2]
                                         for i in range(3)]
        # viewExtents is the height of the picture in cm (measured: a 179.4 mm ring is 863 px
        # of 1440 at extents 30, 431 px at 60; the same at 1000x1000 and 2000x800).
        extents = cv.get('extents') or max(max(ys) - min(ys),
                                           (max(xs) - min(xs)) * height / width) / FIT / 10
        scale = height / (extents * 10)                 # px per mm

        def px_box(pts):
            u = [width / 2 + (_dot(p, right) - _dot(target, right)) * scale for p in pts]
            v = [height / 2 - (_dot(p, up) - _dot(target, up)) * scale for p in pts]
            return [round(min(u)), round(min(v)), round(max(u)), round(max(v))]

        # Line art for the steps; "style": "shaded" for an overview in the model's own colours.
        vp.visualStyle = (adsk.core.VisualStyles.ShadedWithVisibleEdgesOnlyVisualStyle
                          if view.get('style') == 'shaded'
                          else adsk.core.VisualStyles.WireframeWithVisibleEdgesOnlyVisualStyle)
        cam = vp.camera
        tgt = adsk.core.Point3D.create(*(v / 10 for v in target))
        eye = adsk.core.Point3D.create(*(target[i] / 10 + d[i] * 150 for i in range(3)))
        cam.target = tgt
        cam.eye = eye
        cam.upVector = adsk.core.Vector3D.create(*up)
        cam.cameraType = adsk.core.CameraTypes.OrthographicCameraType
        cam.isFitView = False
        cam.viewExtents = extents
        vp.camera = cam

        # The blue is Fusion's selection highlight, as in the hand-made manual.
        sel = ui.activeSelections
        sel.clear()
        for e in to_select:
            sel.add(e)
        vp.refresh()
        if not vp.saveAsImageFile(out_png, width, height):
            raise RuntimeError('saveAsImageFile failed')
        # The camera, for the annotate step: it places labels given in mm with it.
        with open(out_png + '.json', 'w', encoding='utf-8') as f:
            json.dump({'target_mm': list(target), 'right': list(right), 'up': list(up),
                       'px_per_mm': scale, 'size': [width, height]}, f)
        print(f'{name}: {len(wanted)} bodies ({n_copies} as copies), {len(to_select)} highlighted'
              f' -> {out_png}')
        print(f'camera: target_mm {[round(v, 1) for v in target]}, extents {round(extents, 1)},'
              f' {round(scale, 2)} px/mm')
        # Boxes are of the parts' bounding boxes, so a little larger than the lines drawn.
        print(f'drawing px box {px_box(corners)} of {width}x{height}')
        for p, pts in marks.items():
            print(f'highlight "{p}" px box {px_box(pts)}')
    finally:
        ui.activeSelections.clear()
        for i in range(root.customGraphicsGroups.count - 1, -1, -1):
            if root.customGraphicsGroups.item(i).id == GROUP_ID:
                root.customGraphicsGroups.item(i).deleteMe()
        for o, key in sorted(_occs(root), key=lambda x: x[1].count('+')):
            want = vis0.get(key)
            if want is not None and o.isLightBulbOn != want:
                o.isLightBulbOn = want
        for b, want in rootvis0 + bodyvis0:
            if b.isLightBulbOn != want:
                b.isLightBulbOn = want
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
        now = {key: o.isLightBulbOn for o, key in _occs(root)}
        bad = [p for p, v in vis0.items() if now.get(p, v) != v]
        bad += [b.name for b, v in rootvis0 + bodyvis0 if b.isLightBulbOn != v]
        print(f'restored: workspace {ws0}, visibility mismatches {len(bad)}')
