import pathops
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path


def shape(commands):
    p = pathops.Path()
    parse_path(commands, p.getPen())
    return p


def stroke(commands, width):
    p = shape(commands)
    p.stroke(width, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 3)
    p.convertConicsToQuads(.05)
    p.simplify()
    return p


def circle(x, y, r):
    p = pathops.Path()
    k = r * .55228475
    p.moveTo(x+r, y)
    p.cubicTo(x+r, y+k, x+k, y+r, x, y+r)
    p.cubicTo(x-k, y+r, x-r, y+k, x-r, y)
    p.cubicTo(x-r, y-k, x-k, y-r, x, y-r)
    p.cubicTo(x+k, y-r, x+r, y-k, x+r, y)
    p.close()
    return p


def join(*paths):
    result = pathops.Path()
    for p in paths:
        result = pathops.op(result, p, pathops.PathOp.UNION)
    return result


def hole(p, x, y, r):
    return pathops.op(p, circle(x, y, r), pathops.PathOp.DIFFERENCE)


def rays():
    bars = stroke('M-41.5 0H41.5 M0 -71V71 M-29 -29L29 29 M-29 29L29 -29', 6.05)
    return hole(join(bars, circle(0, 0, 10.5)), 0, 0, 4.85)


def cross(pointed):
    a = ('M-23 -23V-77 C-23 -111 -26 -130 -44 -135 H44 '
         'C26 -130 23 -111 23 -77 V-23 H81 '
         'C112 -23 129 -25 135 -38 V38 C129 25 112 23 81 23 H23 '
         'V77 C23 111 26 130 44 135 H-44 C-26 130 -23 111 -23 77 V23 ')
    if pointed:
        a += ('H-74 C-111 23 -139 31 -159 60 '
              'Q-211 22 -278 0 Q-211 -22 -159 -60 '
              'C-139 -33 -111 -23 -74 -23 H-23 Z')
    else:
        a += ('H-81 C-112 23 -129 25 -135 38 V-38 '
              'C-129 -25 -112 -23 -81 -23 H-23 Z')
    return stroke(a, 8.2 if pointed else 7.65)


def terminal():
    point = stroke('M7 0 Q63 -16 98 -48 Q135 -2 207 0 Q135 2 98 48 Q63 16 7 0Z', 8)
    stem = stroke('M198 0H347', 8)
    # The straight edge continues over the curved wing as far as the ring.
    top = stroke('M348 -2L166 -153 Q205 -110 183 -44 Q216 -83 279 -59', 7.8)
    return hole(join(point, stem, top, top.transform(1, 0, 0, -1, 0, 0),
                     circle(365.75, 0, 19.75)), 365.75, 0, 12)


def four_arms():
    arm = stroke('M0 -16 C-6 -49 -28 -94 -56 -119 H56 C28 -94 6 -49 0 -16Z', 8)
    p = circle(0, 0, 20.65)
    for _ in range(4):
        p = join(p, arm)
        arm = arm.transform(0, 1, -1, 0, 0, 0)
    return hole(p, 0, 0, 13.3)


def outline(key):
    return {'9-3': rays, '19-1': lambda: cross(True), '19-2': lambda: cross(False),
            '20-1': terminal, '20-2': four_arms}[key]()


def drawing(key):
    p = outline(key)
    x, y, u, v = p.bounds
    scale = min(1620/(v-y), 1720/(u-x))
    width = 120 + round((u-x)*scale)
    pen = SVGPathPen(None, ntos=lambda v: str(round(v, 3)))
    matrix = (scale, 0, 0, -scale, width/2-(x+u)*scale/2, 800+(y+v)*scale/2)
    p.draw(TransformPen(pen, matrix))
    return dict(path=pen.getCommands(), advance_width=width,
                preserve_commands=True, preserve_coordinates=True)
