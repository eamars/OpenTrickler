"""Design-for-3D-printing check for the active Fusion design.

Runs inside Fusion (through the Fusion MCP script call, read-only). Loads with:

    def run(_context: str):
        g = {'__name__': 'dfm_check', 'UP': None}   # UP: build direction, e.g. (0, 0, 1); None = guess
        exec(open(r'SKILL_DIR\\scripts\\dfm_check.py').read(), g)   # SKILL_DIR: this skill's folder
        g['run']('')

Optional globals set in g before run: UP (tuple), BODIES (list of body names to check, else all
visible solid bodies of the root component, at most MAXBODIES), INCLUDE_COMPONENTS (True to add
the bodies of first-level components, for designs whose printed parts live in components),
PARTS (list of (name, up) pairs, up as '+Z' etc.: checks the named components or bodies anywhere
in an assembly, each with its own build direction, in the axes of the part's own component;
an STL manifest's part names and "up" values plug straight in).

Each body ends in a verdict line: FAIL (would print wrong), WARN (check it on purpose), PASS.
"""
import adsk.core, adsk.fusion, math, collections, time

LAYER = 0.2  # mm
# Holes that need no justification (vertical, mm). Anything else is a fit (bearing, boss, locator)
# and should be one on purpose.
STANDARD_HOLES = {
    1.8: 'M2 into plastic',
    2.3: 'M2.5 into plastic',
    2.8: 'M3 into plastic',
    2.9: 'M2.5 clearance',
    3.4: 'M3 clearance',
    4.7: 'M3 heat insert',
    5.4: 'M5 clearance',
    6.0: 'M3 head counterbore',
    6.2: 'M3 head counterbore (loose)',
    9.7: 'M5 head counterbore',
}
MAX_HORIZONTAL_ROUND = 7.0  # mm: a round side hole above this sags at its top; teardrop or flat roof
MAX_BRIDGE_SPAN = 20.0  # mm: ceilings wider than this both ways need a closer look
MAXBODIES = 16
MAXFACES = 6000

PLANE = adsk.core.SurfaceTypes.PlaneSurfaceType
CYL = adsk.core.SurfaceTypes.CylinderSurfaceType
CONE = adsk.core.SurfaceTypes.ConeSurfaceType
CIRCLE = adsk.core.Curve3DTypes.Circle3DCurveType
LINE = adsk.core.Curve3DTypes.Line3DCurveType
OUTSIDE = adsk.fusion.PointContainment.PointOutsidePointContainment


def _v(p):
    return (p.x, p.y, p.z)


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _unit(a):
    L = math.sqrt(_dot(a, a))
    return (a[0] / L, a[1] / L, a[2] / L)


def _normal(face, pt=None):
    ok, n = face.evaluator.getNormalAtPoint(pt or face.pointOnFace)
    return (n.x, n.y, n.z)


def _mm(cm):
    return cm * 10.0


def _on_grid(h):
    return abs(h / LAYER - round(h / LAYER)) < 0.05  # 0.01 mm


def _guess_up(body):
    """Largest planar face that is outermost along its own normal = the bed face."""
    best = None
    for f in body.faces:
        if f.geometry.surfaceType != PLANE:
            continue
        n = _normal(f)
        p = f.pointOnFace
        # outermost: the face lies on the body's extreme along its own normal
        ext = max(_dot(_v(c), n) for c in _corners(body.boundingBox))
        if abs(_dot(_v(p), n) - ext) > 1e-4:
            continue
        if best is None or f.area > best[0]:
            best = (f.area, n)
    return None if best is None else (-best[1][0], -best[1][1], -best[1][2])


def _corners(bb):
    a, b = _v(bb.minPoint), _v(bb.maxPoint)
    return [adsk.core.Point3D.create(x, y, z) for x in (a[0], b[0]) for y in (a[1], b[1]) for z in (a[2], b[2])]


def _edge_convex(body, e):
    """True if the edge is convex (an outside corner). Test a point just off the edge."""
    fs = e.faces
    if fs.count != 2:
        return None
    ok, mid = e.evaluator.getPointAtParameter(sum(e.evaluator.getParameterExtents()[1:]) / 2)
    n1 = _normal(fs.item(0), mid)
    n2 = _normal(fs.item(1), mid)
    d = (n1[0] - n2[0], n1[1] - n2[1], n1[2] - n2[2])
    if _dot(d, d) < 1e-12:
        return None
    d = _unit(d)
    eps = 0.002  # cm
    p = adsk.core.Point3D.create(mid.x + d[0] * eps, mid.y + d[1] * eps, mid.z + d[2] * eps)
    return body.pointContainment(p) == OUTSIDE


def check_body(body, up):
    out = []
    fail = warn = 0
    faces = body.faces
    if faces.count > MAXFACES:
        return ['  skipped: %d faces (over %d)' % (faces.count, MAXFACES)], 0, 1
    z0 = min(_dot(_v(c), up) for c in _corners(body.boundingBox))
    z1 = max(_dot(_v(c), up) for c in _corners(body.boundingBox))
    axis_aligned = max(abs(c) for c in up) > 0.9999
    out.append('  up=(%g,%g,%g)  height %.2f mm  faces %d' % (round(up[0], 3), round(up[1], 3), round(up[2], 3), _mm(z1 - z0), faces.count))

    levels = set()
    overhangs = []
    ceilings = []
    hanging_cb = []
    vholes = collections.Counter()
    hholes = collections.Counter()
    bores = collections.Counter()
    bed = None
    for f in faces:
        g = f.geometry
        st = g.surfaceType
        if st == PLANE:
            n = _normal(f)
            c = _dot(n, up)
            h = _mm(_dot(_v(f.pointOnFace), up) - z0)
            if abs(abs(c) - 1) < 1e-6:
                levels.add(round(h, 3))
                if c < 0 and h < 1e-3 and (bed is None or f.area > bed.area):
                    bed = f
                if c < 0 and h > 1e-3:
                    span = None
                    if axis_aligned:
                        bb = f.boundingBox
                        ext = [abs(_mm(bb.maxPoint.x - bb.minPoint.x)), abs(_mm(bb.maxPoint.y - bb.minPoint.y)), abs(_mm(bb.maxPoint.z - bb.minPoint.z))]
                        k = [abs(x) for x in up].index(max(abs(x) for x in up))
                        ext.pop(k)
                        span = min(ext)
                    ceilings.append((h, _mm(_mm(f.area)), span))
                    for lp in f.loops:
                        if not lp.isOuter and any(ed.geometry.curveType == CIRCLE for ed in lp.edges):
                            dia = max(_mm(2 * ed.geometry.radius) for ed in lp.edges if ed.geometry.curveType == CIRCLE)
                            hanging_cb.append((round(h, 2), round(dia, 2)))
            elif c < -0.7072 and _mm(_mm(f.area)) > 1.0:
                top = max(_mm(_dot(_v(k), up) - z0) for k in _corners(f.boundingBox))
                if top > LAYER + 1e-3:  # an edge break inside the first layer is never supported
                    overhangs.append((round(h, 1), round(_mm(_mm(f.area))), round(90 - math.degrees(math.acos(-c)))))
        elif st == CYL:
            ax = _unit((g.axis.x, g.axis.y, g.axis.z))
            p, o = _v(f.pointOnFace), _v(g.origin)
            dp = (p[0] - o[0], p[1] - o[1], p[2] - o[2])
            t = _dot(dp, ax)
            rad = (dp[0] - t * ax[0], dp[1] - t * ax[1], dp[2] - t * ax[2])
            concave = _dot(_normal(f), rad) < 0
            full = any(ed.geometry.curveType == CIRCLE for ed in f.edges)
            dia = round(_mm(2 * g.radius), 2)
            a = abs(_dot(ax, up))
            if concave and not full and a > 0.999 and dia > 10:
                bores[dia] += 1  # bore broken by a groove, slot or seam relief
            if not (full and concave):
                continue
            if a > 0.999:
                vholes[dia] += 1
            elif a < 0.001:
                hholes[dia] += 1

    # 1. layer grid: the slicer moves an off-grid level by up to half a layer. That matters
    # (FAIL) only where it leaves less than one layer between two levels; otherwise WARN.
    lv = sorted(levels)
    off = [x for x in lv if not _on_grid(x)]
    if off:
        thin = [(a, b) for a, b in zip(lv, lv[1:]) if b - a < LAYER - 1e-3]
        err = max(abs(x - round(x / LAYER) * LAYER) for x in off)
        if thin:
            fail += 1
            out.append('  FAIL levels closer than one layer (mm): %s -- one of them vanishes in the slice' % thin[:10])
        warn += 1
        out.append('  WARN flat levels off the %.1f mm layer grid (mm from bed): %s -- the slicer moves each by up to %.2f mm' % (LAYER, off[:20], err))
    # 2. overhangs: the profile supports anything flatter than 45 deg from horizontal
    if overhangs:
        fail += 1
        out.append('  FAIL overhangs flatter than 45 deg from horizontal, which the slicer will support (h mm, area mm2, deg from horizontal): %s' % sorted(overhangs)[:12])
    # 3. hanging counterbores (ring ceiling around a round hole) -> sacrificial bridge layers
    if hanging_cb:
        warn += 1
        out.append('  WARN round hole through a downward-facing ceiling (h, hole dia): %s -- add stacked bridge layers (slot, then square, %.1f mm each) or print it the other way up' % (sorted(set(hanging_cb))[:12], LAYER))
    wide = [(round(h, 1), round(a), round(s, 1)) for h, a, s in ceilings if s is not None and s > MAX_BRIDGE_SPAN]
    if wide:
        warn += 1
        out.append('  WARN flat ceilings bridging more than %d mm (h, area mm2, short span mm): %s' % (MAX_BRIDGE_SPAN, sorted(wide)[:10]))
    # 4. holes
    odd = {d: n for d, n in vholes.items() if not any(abs(d - s) < 0.026 for s in STANDARD_HOLES)}
    std = {d: n for d, n in vholes.items() if d not in odd}
    out.append('  vertical holes (dia mm: count) standard %s' % dict(sorted(std.items())))
    if odd:
        warn += 1
        out.append('  WARN vertical holes outside the hole table: %s -- each must be a fit on purpose (bearing, locator, boss)' % dict(sorted(odd.items())))
    if bores:
        out.append('  info interrupted vertical bores (dia mm: segments) %s -- fits: check each is sized on purpose' % dict(sorted(bores.items())))
    big_h = {d: n for d, n in hholes.items() if d > MAX_HORIZONTAL_ROUND}
    if hholes:
        out.append('  side holes (dia mm: count) %s' % dict(sorted(hholes.items())))
    if big_h:
        warn += 1
        out.append('  WARN round side holes over %.0f mm: %s -- teardrop or flat roof, or turn the hole vertical' % (MAX_HORIZONTAL_ROUND, dict(sorted(big_h.items()))))
    # 5. vertical edges
    sharp_out = sharp_in = 0
    for e in body.edges:
        g = e.geometry
        if g.curveType != LINE:
            continue
        s, en = _v(g.startPoint), _v(g.endPoint)
        d = (en[0] - s[0], en[1] - s[1], en[2] - s[2])
        L = math.sqrt(_dot(d, d))
        if L < 1e-5 or abs(abs(_dot(d, up)) / L - 1) > 1e-4:
            continue
        fs = e.faces
        if fs.count != 2 or any(fs.item(i).geometry.surfaceType != PLANE for i in range(2)):
            continue
        cv = _edge_convex(body, e)
        if cv:
            sharp_out += 1
        elif cv is False:
            sharp_in += 1
    if sharp_out:
        warn += 1
        out.append('  WARN %d sharp outside vertical edges -- fillet them (r0.8-1 small parts, more on large flat parts)' % sharp_out)
    if sharp_in:
        out.append('  info %d sharp inside vertical corners (the nozzle rounds them to ~r0.25 anyway; relieve them where a square part must seat)' % sharp_in)
    # 6. bottom perimeter
    if bed is None:
        warn += 1
        out.append('  WARN no flat face on the bed at this orientation')
    else:
        kinds = collections.Counter()
        chamfer_h = set()
        for lp in bed.loops:
            if not lp.isOuter:
                continue
            for e in lp.edges:
                other = [fx for fx in e.faces if fx != bed]
                if not other:
                    continue
                of = other[0]
                st = of.geometry.surfaceType
                if st == PLANE:
                    c = abs(_dot(_normal(of), up))
                    if 0.05 < c < 0.95:
                        kinds['chamfer'] += 1
                        chamfer_h.add(round(max(_mm(_dot(_v(vx.geometry), up) - z0) for vx in of.vertices), 2))
                    else:
                        kinds['sharp'] += 1
                elif st == CONE:
                    kinds['chamfer'] += 1  # chamfer on a round outline or round a rounded corner
                    chamfer_h.add(round(max(_mm(_dot(_v(c), up) - z0) for c in _corners(of.boundingBox)), 2))
                elif st == CYL:
                    ax = _unit((of.geometry.axis.x, of.geometry.axis.y, of.geometry.axis.z))
                    kinds['fillet' if abs(_dot(ax, up)) < 0.01 else 'sharp'] += 1  # vertical cylinder wall = no edge break
                else:
                    kinds['other'] += 1
        out.append('  bottom outer edge: %s; chamfer heights mm %s' % (dict(kinds), sorted(chamfer_h)))
        if kinds.get('sharp') or kinds.get('fillet'):
            warn += 1
            out.append('  WARN bottom outer edge not fully chamfered (%d sharp, %d filleted) -- 45 deg chamfer, 0.3-0.4 mm; a bottom fillet is an overhang' % (kinds.get('sharp', 0), kinds.get('fillet', 0)))
        offc = [h for h in chamfer_h if not _on_grid(h)]
        if offc:
            out.append('  info bottom chamfer heights %s are not whole layers: fine for elephant foot (the first layer is inset), prefer 0.4/0.6 on new parts' % offc)
    return out, fail, warn


AXES = {'+X': (1, 0, 0), '-X': (-1, 0, 0), '+Y': (0, 1, 0), '-Y': (0, -1, 0), '+Z': (0, 0, 1), '-Z': (0, 0, -1)}


def _find_parts(design, name):
    """Bodies of the component called `name`, else bodies called `name`, anywhere in the tree.
    Native bodies, so geometry is in the axes of the part's own component: an STL manifest's
    "up" names an axis of the part's own component."""
    root = design.rootComponent
    for b in root.bRepBodies:
        if b.name == name and b.isSolid:
            return [b]
    by_body = []
    for occ in root.allOccurrences:
        comp = occ.component
        if comp.name == name or comp.name.startswith(name + ' v'):
            return [b for b in comp.bRepBodies if b.isSolid and b.volume >= 0.01]
        if not by_body:
            by_body = [b for b in comp.bRepBodies if b.isSolid and b.name == name]
    return by_body


def _check_and_print(label, body, up):
    print('BODY %s' % label)
    if up is None:
        print('  no outermost flat face to stand on: set UP')
        return
    lines, fail, warn = check_body(body, _unit(up))
    for ln in lines:
        print(ln)
    print('  VERDICT %s (%d fail, %d warn)' % ('FAIL' if fail else ('WARN' if warn else 'PASS'), fail, warn))


def run(_context: str):
    t0 = time.time()
    app = adsk.core.Application.get()
    # the document may be open in another workspace (Animation): take its design product
    design = adsk.fusion.Design.cast(app.activeDocument.products.itemByProductType('DesignProductType'))
    g = globals()
    up_cfg = g.get('UP')
    names = g.get('BODIES')
    print('doc %s' % app.activeDocument.name)
    parts = g.get('PARTS')  # [(name, '+Z'), ...]: check named parts anywhere in the tree
    if parts:
        for name, up in parts:
            found = _find_parts(design, name)
            if not found:
                print('PART %s: not found' % name)
            for b in found:
                _check_and_print('%s / %s' % (name, b.name), b, AXES.get(up, up))
        print('elapsed %.1fs' % (time.time() - t0))
        return
    bodies = [b for b in design.rootComponent.bRepBodies if b.isSolid and b.isVisible]
    if g.get('INCLUDE_COMPONENTS'):  # off by default: inserted parts (Pi, camera, screws) are not printed
        for occ in design.rootComponent.occurrences:
            if len(bodies) >= MAXBODIES:
                break
            bodies += [b for b in occ.component.bRepBodies if b.isSolid and b.isVisible]
    if names:
        bodies = [b for b in bodies if b.name in names]
    for b in bodies[:MAXBODIES]:
        if b.volume < 0.01:  # < 10 mm3: markers, not parts
            continue
        up = tuple(up_cfg) if up_cfg else _guess_up(b)
        _check_and_print(b.name, b, up)
    print('elapsed %.1fs' % (time.time() - t0))
