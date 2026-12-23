"""Metal corners in local image axes, increasing right and down."""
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


class CubicPen(SVGPathPen):
    def _qCurveToOne(self, pt1, pt2):
        start = self._getCurrentPoint()
        c1 = tuple((x + 2*y) / 3 for x, y in zip(start, pt1))
        c2 = tuple((x + 2*y) / 3 for x, y in zip(pt2, pt1))
        self._curveToOne(c1, c2, pt2)


def subtract(ink, *openings):
    return pathops.op(ink, join(*openings), pathops.PathOp.DIFFERENCE)


def reflect(p, width):
    return p.transform(-1, 0, 0, 1, width, 0)


def swap(p):
    return p.transform(0, 1, 1, 0, 0, 0)


def rect(x, y, u, v):
    return shape(f'M{x} {y}H{u}V{v}H{x}Z')


def ring(x, y, a, b):
    return subtract(circle(x, y, a), circle(x, y, b))


def pair(p):
    return join(p, swap(p))


def inset(k):
    if k == '400':
        return pair(join(rect(89, 5, 100, 239), rect(133, 133, 137, 239)))
    return pair(join(rect(110, 5, 134, 269), rect(176, 176, 183, 269)))


def pointed():
    arm = join(circle(118, 10, 5.1),
               shape('M111 110Q118 47 115 30Q105 15 103 33Q92 38 95 24'
                     'C97 14 112 16 118 24C123 16 140 14 141 26Q143 36 133 35'
                     'Q132 15 121 30Q119 50 123 76Q129 111 135 66H139V138H101Z'),
               circle(101, 33, 5.8), circle(135, 33, 5.8))
    end = shape('M103 26Q100 36 94 28Q94 18 103 19Z')
    tip = join(stroke('M21 21L128 128', 7.9), circle(21, 21, 6.6),
               circle(68, 68, 16), shape('M79 76Q106 92 126 98L99 126Q91 96 79 76Z'))
    plume = join(shape('M44 41C40 11 62 12 62 23Q61 32 54 27Q47 13 51 33L61 56L49 49Z'),
                 circle(56, 24, 5.9))
    return subtract(join(pair(join(arm, end, plume)), tip), circle(68, 68, 7.22))


def square_scroll():
    corner = join(shape('M5 5Q17 13 29 13H52V52H12V28Q12 15 5 5Z'),
                  rect(10, 16, 43, 35))
    corner = subtract(corner, shape('M26 47V30Q26 26 30 26H47V32H34Q31 32 31 36V47Z'),
                      circle(40.2, 40.2, 5.46))
    # Scrolls curl back against the inside shoulder of each bar.
    bend = join(rect(58, 13, 72, 123), rect(58, 13, 161, 27), rect(77, 33, 161, 38.6),
                rect(77, 33, 83, 116),
                shape('M58 116H72Q72 142 55 144Q39 147 37 134C34 120 43 114 52 118'
                      'Q61 124 55 133Q49 137 47 131C51 119 39 122 43 133Q48 143 56 134Z'),
                stroke('M80 113Q82 139 55 141', 5.15), circle(51, 131, 4.4),
                shape('M157 20Q157 6 167 6Q177 6 177 17V34Q177 46 166 44Q157 43 157 34Z'))
    return subtract(join(corner, pair(bend)), pair(stroke('M168 15V36', 4.9)))


def plumed():
    arm = join(rect(136, 37, 162, 308),
               shape('M149 4L163 18Q157 24 157 43C177 8 205 42 177 54Q186 27 165 38'
                     'Q159 43 161 52H137Q137 33 124 36Q117 38 121 54'
                     'C94 44 119 9 141 43Q141 23 135 18Z'
                     'M124 315C124 296 142 300 149 300C168 300 175 304 175 315'
                     'C175 323 172 323 149 323C127 323 124 323 124 315Z'))
    return subtract(join(pair(arm), ring(149, 149, 76, 50)), pair(stroke('M138 315H160', 5.23)))


def fine():
    arm = join(rect(101, 32, 107.2, 201), rect(114.8, 32, 121, 201),
               shape('M111 4Q128 25 118 32L104 32Q94 25 111 4Z'),
               stroke('M104 31C97 11 76 30 93 40Q85 31 94 30Q101 30 105 44'
                      'M118 31C125 11 146 30 129 40Q137 31 128 30Q121 30 117 44', 4.75),
               stroke('M97 204Q111 193 125 204', 6.4))
    wheel = subtract(join(pair(arm), ring(111, 111, 43.5, 38.65)),
                     circle(111, 21, 2.5), circle(21, 111, 2.5),
                     shape('M111 98L124 111L111 124L98 111Z'))
    return join(wheel, stroke('M102 102L120 120M102 120L120 102', 4.45))


def dotted():
    head = shape('M138 5Q149 28 164 32L169 46Q158 47 155 61V119H121V61'
                 'Q118 47 107 46L112 32Q127 28 138 5Z')
    foot = join(rect(121, 149, 155, 224), stroke('M123 223H153', 19))
    outer = join(pair(join(head, foot)), circle(138, 138, 56))
    # The white line runs round the arms, with a spot in every quarter.
    band = join(shape('M138 19Q143 34 158 38Q148 39 148 55V220H128V55Q128 39 118 38Q133 34 138 19Z'),
                stroke('M120 224H156', 5.4))
    inner = join(shape('M138 27Q140 39 145 42Q144 45 144 51V224H132V51Q132 45 131 42Z'),
                 circle(138, 34, 3))
    shell = subtract(outer, pair(band), circle(138, 138, 49))
    core = join(pair(inner), ring(138, 138, 43, 30))
    return join(shell, core, *(circle(x, y, 5.8) for x in [121, 155] for y in [121, 155]))


def trumpet():
    fan = join(stroke('M9 24Q11 7 31 5Q40 33 65 56Q34 31 9 30Z'
                      'M23 34Q25 23 36 19M12 21L25 27M19 11L29 22M25 7L32 20', 1.58),
               shape('M30 37L40 25Q49 42 65 56Q43 41 30 37Z'))
    side = join(stroke('M21 43Q68 79 68 119Q68 148 58 150'
                       'M68 128Q62 129 54 124Q48 127 41 120Q53 109 48 91Q46 72 21 43'
                       'M54 124Q57 118 57 110', 1.68),
                shape('M43 75Q64 86 67 114L50 111Q55 103 43 75Z'),
                circle(57, 149, 3.4))
    point = subtract(shape('M123 135Q130 114 144 122Q149 125 148 135Q147 144 151 150'
                           'Q144 146 132 148Q119 150 123 135Z'),
                     shape('M125 136Q129 124 141 123C154 127 121 157 125 136Z'))
    return join(fan, pair(side), pair(rect(77, 5, 87, 153)),
                pair(stroke('M21 43L137 137M52 52L137 137M110 155V109H155', 1.85)), point)


def outline(key):
    if key in ['400', '420']:
        return inset(key)
    mark = {'285': pointed, '348': square_scroll,
            '469': plumed, '375': fine, '398': dotted, '434': trumpet}[key]()
    result = pathops.Path()
    for contour in mark.contours:
        if contour.area > 3:
            result.addPath(contour)
    result.simplify()
    return result


def drawing(key):
    p = outline(key)
    x, y, right, bottom = p.bounds
    scale = 1760/max(right-x, bottom-y)
    pen = CubicPen(None, ntos=lambda v: str(round(v*32)/32))
    p.draw(TransformPen(pen, (scale, 0, 0, -scale, 60-x*scale,
                              800+(bottom+y)*scale/2)))
    return dict(path=pen.getCommands(), advance_width=round(120+(right-x)*scale),
                preserve_commands=True, preserve_coordinates=True)
