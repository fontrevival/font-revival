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


def union(*outlines):
    result = pathops.Path()
    for p in outlines:
        result = pathops.op(result, p, pathops.PathOp.UNION)
    return result


def remove(base, *cutouts):
    return pathops.op(base, union(*cutouts), pathops.PathOp.DIFFERENCE)


def corner():
    # Palmer & Rey 1887, leaf 188, upright corner in its crop.
    # The long strokes of the square meet at (51, 60).
    groups = [
        ('M51 4 V60 H110', 2.05),
        ('M55 11 V38 M58.5 15 V29 M62 18 V23', 1.92),
        ('M68 56.5 H101 M79 52.7 H97 M89 48.8 H93', 1.96),
        ('M51 60 L92 19', 2.31),
        ('M63 43 L83 23 M68 33 L80 21 M71 24 L74 21', 1.99),
        ('M68 48 L88 28 M77 44 L89 32 M86 39 L89 36', 1.99),
    ]
    return union(*[stroke(d, w) for d, w in groups])


def bud():
    # Chicago, scan 421, No. 55. Give the lobes the same turn.
    sprig = shape(
        'M29 3 C38 3 40 14 31 18 L31 26 '
        'C37 23 41 15 49 16 C56 17 53 24 47 24 '
        'Q38 24 33 29 C40 29 45 32 43 37 '
        'C42 42 35 41 33 38 L31 52 Q29 56 27 52 '
        'L25 39 C20 43 15 40 15 37 C15 30 21 29 25 29 '
        'Q20 25 10 24 C2 23 3 16 8 16 C16 15 22 22 27 26 L27 18 C18 15 20 3 29 3Z')
    leaf = union(
        stroke('M29 35 C14 23 7 29 7 37 C7 40 11 43 15 40', 3.05),
        shape('M28 35 C8 32 1 36 5 46 Q7 52 15 52 Q18 52 17 50 C10 48 10 43 16 42 Q23 40 28 43Z'))
    return union(sprig, leaf, leaf.transform(-1, 0, 0, 1, 58, 0))


def fan():
    # Each vertical arc has its own radius. The print closes at the right.
    ribs = [
        ('M14.8 4 Q20 19 14.7 35', 2.25),
        ('M19.6 4 Q25.8 19 19 34', 2.5),
        ('M24.3 4.7 Q31.7 19 24 33', 2.77),
        ('M29.2 6 Q36.6 19 29 31', 2.8),
        ('M34.4 8.8 Q41.4 19 34.2 28.4', 2.85),
    ]
    tip = shape('M39 10.5 C43 11.7 47.3 15 47.3 19 C47.3 23 43 26 39 27.4 Q44.5 19 39 10.5Z')
    return union(tip, *[stroke(d, w) for d, w in ribs])


def outline(key):
    if key == 'A4':
        return union(stroke('M5 13 H100', 4.1), shape(
            'M30 13 Q32 6 38 5 H69 L61 13Z'))
    if key == 'A46':
        return corner()
    if key == 'A55':
        return bud()
    if key == 'B11':
        return fan()
    if key == 'C51':
        return shape(
            'M10 4 C7 1 14 2 15 4 C23 20 24 36 16 59 '
            'C9 79 8 88 14 100 Q15 105 9 102 '
            'C0 87 2 68 9 47 C16 25 15 13 10 4Z')
    raise KeyError(key)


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
