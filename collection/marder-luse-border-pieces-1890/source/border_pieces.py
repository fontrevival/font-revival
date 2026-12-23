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


def turn():
    # Half Nonpareil No. 58, from the long runs on printed page 424.
    lam, a, w, r, N = 50, 6.09, 4.9, 15.7, 5
    length = lam * .5
    reach = .365 * length
    p = pathops.Path()

    def h(i):
        return 2*a*(i % 2)

    p.moveTo(h(N), r+N*length)
    for i in reversed(range(N)):
        p.cubicTo(h(i+1), r+(i+1)*length-reach, h(i), r+i*length+reach,
                  h(i), r+i*length)
    v = r * (1-.55228475)
    p.cubicTo(0, v, v, 0, r, 0)
    for i in range(N):
        p.cubicTo(r+i*length+reach, h(i), r+(i+1)*length-reach, h(i+1),
                  r+(i+1)*length, h(i+1))
    p.stroke(w, pathops.LineCap.BUTT_CAP, pathops.LineJoin.ROUND_JOIN, 4)
    p.convertConicsToQuads(.006)
    p.simplify()
    return p


def flower():
    # Pica No. 128. The centre lies half a rule above the centre of the frame.
    block = shape('M-30 -30H30V30H-30Z')
    cut = shape('M-12 -17 L-8 -22 C-8 -13 8 -13 8 -22 L12 -17 '
                'Q0 -8 -12 -17Z')
    cut.addPath(circle(20.3, -20.3, 3.55))
    for _ in range(4):
        block = pathops.op(block, cut, pathops.PathOp.DIFFERENCE)
        cut = cut.transform(0, 1, -1, 0, 0, 0)
    block = hole(block, 0, 0, 3.66)
    return join(block, shape('M-50 -46H-40V45H30V55H-50Z M40 -46H50V55H40Z'))


def scroll():
    # The open neck and lower curl are clearest on the foot of the frame.
    p = shape(
        'M0 1 Q13 0 13 13 V48 Q13 66 29 66 H78 Q87 66 91 60 '
        'C83 65 74 64 72 53 Q71 47 68 47 C63 47 64 60 54 60 '
        'C45 60 46 48 41 48 C36 48 37 59 26 59 Q17 59 17 47 '
        'Q17 32 32 32 H37 Q44 32 44 25 Q44 21 41 21 '
        'C37 21 36 29 28 29 Q17 29 17 17 Q17 1 33 1 H100 V6 H34 '
        'Q22 6 22 16 Q22 20 25 20 C29 20 29 11 38 11 Q49 11 49 23 '
        'Q49 36 39 36 H33 Q22 36 22 46 Q22 51 25 51 '
        'C29 51 29 40 39 40 C48 40 49 51 53 51 '
        'C57 51 58 38 68 38 Q76 38 79 49 C80 55 84 51 84 42 '
        'Q84 30 77 30 H69 Q58 32 58 22 Q58 12 71 12 H86 '
        'Q98 12 98 23 V49 Q98 70 81 70 H22 Q3 70 3 51 V12 Q3 5 0 1Z')
    counter = shape('M70 24 Q70 21 77 21 H84 Q93 21 92 32 '
                    'Q89 27 80 27 H76 Q70 27 70 24Z')
    return pathops.op(p, counter, pathops.PathOp.DIFFERENCE)


def outline(key):
    return {'b58c': turn, 'b128s': flower, 'b140u3': scroll}[key]()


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
