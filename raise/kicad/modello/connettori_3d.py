"""Writes simplified STEP models of the two right-angle 2.00 mm connectors (J2 2x10, J3 2x8).

KiCad's library footprint for the JST PHD family names a STEP file that KiCad does not ship.
Outline from that footprint (Fab layer), height and contact shape estimated from the photos.
Usage: python connettori_3d.py <output folder>
"""
import os
import sys

HOUSING, METAL = (0.87, 0.80, 0.65), (0.75, 0.75, 0.72)
HEIGHT = 7.8  # estimated


def boxes(columns):
    x0, x1 = -1.95, 2 * (columns - 1) + 1.95
    out = [
        ((x0, -9, 0), (x1, -3.6, 0.8), HOUSING),               # floor
        ((x0, -9, HEIGHT - 0.8), (x1, -3.6, HEIGHT), HOUSING),  # roof
        ((x0, -9, 0.8), (x0 + 1, -3.6, HEIGHT - 0.8), HOUSING),
        ((x1 - 1, -9, 0.8), (x1, -3.6, HEIGHT - 0.8), HOUSING),
        ((x0, -3.6, 0), (x1, -2.6, HEIGHT), HOUSING),           # wall holding the contacts
        ((x0, -2.6, 0), (x0 + 1, 0.5, HEIGHT), HOUSING),        # cheeks
        ((x1 - 1, -2.6, 0), (x1, 0.5, HEIGHT), HOUSING),
    ]
    h = 0.25
    for c in range(columns):
        x = 2 * c
        for y, z in ((0, 4.9), (-2, 2.9)):
            out.append(((x - h, y - h, -3.0), (x + h, y + h, z + h), METAL))
            out.append(((x - h, -8, z - h), (x + h, y - h, z + h), METAL))
    return out


def step(name, solids):
    lines = []

    def add(text):
        lines.append(text)
        return '#%d' % len(lines)

    def num(v):
        return '%.5f' % v

    def refs(items):
        return '(' + ','.join(items) + ')'

    def point(p):
        return add("CARTESIAN_POINT('',(%s))" % ','.join(map(num, p)))

    def direction(d):
        return add("DIRECTION('',(%s))" % ','.join(map(num, d)))

    app = add("APPLICATION_CONTEXT('automotive design')")
    add("APPLICATION_PROTOCOL_DEFINITION('international standard','automotive_design',2000,%s)" % app)
    pctx = add("PRODUCT_CONTEXT('',%s,'mechanical')" % app)
    prod = add("PRODUCT('%s','%s','',(%s))" % (name, name, pctx))
    form = add("PRODUCT_DEFINITION_FORMATION('','',%s)" % prod)
    dctx = add("PRODUCT_DEFINITION_CONTEXT('part definition',%s,'design')" % app)
    pdef = add("PRODUCT_DEFINITION('design','',%s,%s)" % (form, dctx))
    shape = add("PRODUCT_DEFINITION_SHAPE('','',%s)" % pdef)
    mm = add("(LENGTH_UNIT() NAMED_UNIT(*) SI_UNIT(.MILLI.,.METRE.))")
    rad = add("(NAMED_UNIT(*) PLANE_ANGLE_UNIT() SI_UNIT($,.RADIAN.))")
    sr = add("(NAMED_UNIT(*) SI_UNIT($,.STERADIAN.) SOLID_ANGLE_UNIT())")
    unc = add("UNCERTAINTY_MEASURE_WITH_UNIT(LENGTH_MEASURE(1.E-05),%s,'distance_accuracy_value','')" % mm)
    ctx = add("(GEOMETRIC_REPRESENTATION_CONTEXT(3) GLOBAL_UNCERTAINTY_ASSIGNED_CONTEXT((%s)) "
              "GLOBAL_UNIT_ASSIGNED_CONTEXT((%s,%s,%s)) REPRESENTATION_CONTEXT('',''))" % (unc, mm, rad, sr))
    origin = add("AXIS2_PLACEMENT_3D('',%s,%s,%s)" % (point((0, 0, 0)), direction((0, 0, 1)), direction((1, 0, 0))))

    # corners numbered x + 2y + 4z; each face counterclockwise seen from outside
    faces = [((0, 2, 3, 1), (0, 0, -1)), ((4, 5, 7, 6), (0, 0, 1)), ((0, 1, 5, 4), (0, -1, 0)),
             ((2, 6, 7, 3), (0, 1, 0)), ((0, 4, 6, 2), (-1, 0, 0)), ((1, 3, 7, 5), (1, 0, 0))]
    breps, styled = [], []
    for lo, hi, colour in solids:
        xyz = [tuple((lo, hi)[(i >> a) & 1][a] for a in range(3)) for i in range(8)]
        pts = [point(p) for p in xyz]
        verts = [add("VERTEX_POINT('',%s)" % p) for p in pts]
        edges, made = {}, []

        def edge(a, b):
            key = (min(a, b), max(a, b))
            if key not in edges:
                p, q = xyz[key[0]], xyz[key[1]]
                length = sum(abs(q[i] - p[i]) for i in range(3))
                vec = add("VECTOR('',%s,1.)" % direction([(q[i] - p[i]) / length for i in range(3)]))
                line = add("LINE('',%s,%s)" % (pts[key[0]], vec))
                edges[key] = add("EDGE_CURVE('',%s,%s,%s,.T.)" % (verts[key[0]], verts[key[1]], line))
            return add("ORIENTED_EDGE('',*,*,%s,%s)" % (edges[key], '.T.' if a < b else '.F.'))

        for loop, normal in faces:
            oriented = [edge(loop[i], loop[(i + 1) % 4]) for i in range(4)]
            bound = add("FACE_OUTER_BOUND('',%s,.T.)" % add("EDGE_LOOP('',%s)" % refs(oriented)))
            ref = (0, 1, 0) if normal[0] else (1, 0, 0)
            place = add("AXIS2_PLACEMENT_3D('',%s,%s,%s)" % (pts[loop[0]], direction(normal), direction(ref)))
            made.append(add("ADVANCED_FACE('',(%s),%s,.T.)" % (bound, add("PLANE('',%s)" % place))))
        brep = add("MANIFOLD_SOLID_BREP('',%s)" % add("CLOSED_SHELL('',%s)" % refs(made)))
        rgb = add("COLOUR_RGB('',%s)" % ','.join(map(num, colour)))
        area = add("FILL_AREA_STYLE('',(%s))" % add("FILL_AREA_STYLE_COLOUR('',%s)" % rgb))
        side = add("SURFACE_SIDE_STYLE('',(%s))" % add("SURFACE_STYLE_FILL_AREA(%s)" % area))
        style = add("PRESENTATION_STYLE_ASSIGNMENT((%s))" % add("SURFACE_STYLE_USAGE(.BOTH.,%s)" % side))
        styled.append(add("STYLED_ITEM('',(%s),%s)" % (style, brep)))
        breps.append(brep)
    rep = add("ADVANCED_BREP_SHAPE_REPRESENTATION('',%s,%s)" % (refs([origin] + breps), ctx))
    add("SHAPE_DEFINITION_REPRESENTATION(%s,%s)" % (shape, rep))
    add("MECHANICAL_DESIGN_GEOMETRIC_PRESENTATION_REPRESENTATION('',%s,%s)" % (refs(styled), ctx))
    head = ("ISO-10303-21;\nHEADER;\nFILE_DESCRIPTION(('simplified connector'),'2;1');\n"
            "FILE_NAME('%s.step','2026-12-23T00:00:00',(''),(''),'','','');\n"
            "FILE_SCHEMA(('AUTOMOTIVE_DESIGN { 1 0 10303 214 1 1 1 1 }'));\nENDSEC;\nDATA;\n" % name)
    return head + ''.join('#%d=%s;\n' % (i, l) for i, l in enumerate(lines, 1)) + "ENDSEC;\nEND-ISO-10303-21;\n"


if __name__ == '__main__':
    for ref, columns in (('J2', 10), ('J3', 8)):
        with open(os.path.join(sys.argv[1], ref + '.step'), 'w', newline='\n') as f:
            f.write(step(ref, boxes(columns)))
