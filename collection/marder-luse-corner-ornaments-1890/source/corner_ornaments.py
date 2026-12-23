"""Curled corners and companion rule pieces. Ink coordinates increase right and down."""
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


def net():
    arm = join(stroke('M10 10Q33 23 56 27Q47 45 54 75Q57 104 79 117Q90 132 87 141'
                      'M44 49Q71 44 112 54Q120 77 146 76Q159 77 164 99'
                      'Q168 126 191 119C219 109 192 85 180 103', 5.1),
               shape('M68 71C56 4 129 -9 153 21Q107 7 88 41'
                     'C55 93 146 153 205 120Q186 161 201 201'
                     'Q184 198 164 193L164 185L188 189Q176 161 189 136'
                     'Q111 149 78 96Q70 81 68 71Z'),
               stroke('M85 127Q105 147 128 146Q145 160 189 164'
                      'M109 53C115 37 122 38 128 50'
                      'M111 55Q131 81 148 70Q161 62 162 43', 5.1),
               shape('M140 75Q150 75 152 51Q171 41 150 28Q169 20 167 50'
                     'Q165 77 135 79Z'),
               stroke('M141 20Q136 35 144 43M156 29C142 -2 168 3 183 22'
                      'C199 40 214 9 195 8M153 17Q179 47 198 32', 7.9),
               shape('M145 11C159 0 171 14 184 22Q193 30 200 28'
                     'Q192 41 176 35Q190 54 203 42Q208 66 191 61'
                     'Q183 58 173 41Q165 28 152 26Z'),
               stroke('M165 32Q181 63 194 71C213 82 201 102 190 91Q177 78 194 74', 4.9),
               circle(179, 103, 7.35), circle(144, 42, 8.2),
               stroke('M128 69Q154 93 168 134', 4.2))
    return subtract(pair(arm), pair(shape('M143 20L155 32L151 36Z'
                                         'M147 91L153 111Q147 103 147 91Z')))


def curled():
    tip = join(stroke('M10 10H34L41 19Q51 3 62 12Q55 27 70 34'
                      'C60 17 90 16 91 42C93 63 73 64 66 46', 5.75),
               shape('M12 11L44 42L52 38Q39 28 41 17Q46 40 62 19'
                     'C56 53 79 31 69 30C89 30 91 54 72 58L49 54Q44 44 32 45'
                     'L12 34Z'))
    arm = join(shape('M86 45C100 -3 151 -3 177 32Q147 21 134 19'
                     'C103 14 98 51 116 51Q121 51 119 44Q107 43 121 32'
                     'C125 29 129 32 134 37Q152 51 174 39Q170 66 155 60'
                     'Q142 56 137 42Q129 41 130 48Q126 65 113 64Q98 62 86 45Z'),
               stroke('M119 33C144 16 145 50 174 34Q197 28 201 10', 8),
               shape('M147 42Q181 53 195 10L205 9Q197 39 160 48Z'),
               stroke('M72 37Q85 43 77 56M60 57Q71 77 82 67Q90 65 89 78Q85 83 96 90L100 100', 5.6),
               shape('M49 42Q68 47 75 60Q68 70 59 67L51 64Q43 70 35 61Z'))
    return subtract(pair(join(tip, arm)), shape('M40 45L48 36L59 46L53 54L45 53Z'),
                    pair(shape('M18 13L33 14L43 34L34 26ZM49 27L55 16L55 26Z'
                               'M76 39Q93 39 83 55Q79 58 75 57Q75 51 69 48Z'
                               'M126 31Q141 30 155 35Q144 34 126 31Z')))


def stripe():
    # The curved line and two triangles continue at the edges of this half-height module.
    left = join(shape('M3 0H10L6.5 6Z'), shape('M0 1L6.4 17.5L0 33Z'),
                stroke('M0 49C5 49 4 44 0 41', 1.26))
    stripe = shape('M12.5 0L18.6 17.5L12.5 37L6.4 17.5Z')
    hatching = [rect(5, y, 20, y+.94) for y in [6, 9, 12, 15, 18, 21, 24, 27, 30]]
    lined = pathops.op(stripe, join(*hatching), pathops.PathOp.INTERSECTION)
    return join(left, reflect(left, 25), rect(0, 0, 25, .97),
                lined, stroke('M12.5 1.5L18.6 17.5L12.5 37L6.4 17.5Z', 1.3),
                stroke('M0 41Q12.5 31 25 41', 1.48),
                shape('M12.5 34L15 44L12.5 50L10 44Z'))


def chain():
    diamond = shape('M0 1L14 21L0 39Z')
    hatch = pathops.op(diamond, join(*(rect(0, i, 14, i+1.1) for i in range(16, 40, 4))),
                       pathops.PathOp.INTERSECTION)
    left = join(hatch, stroke('M0 1L14 21L0 39M4.5 13L8 29', 1.5),
                shape('M0 0H5L0 11Z'), rect(0, 12, 1.3, 41), circle(0, 45, 4.8))
    left = subtract(left, shape('M0 9Q4 9 5.3 5.3L7.8 11Q4 14 0 14Z'))
    left = join(left, stroke('M0 13Q4 13 7 10', 1.7))
    centre = subtract(shape('M11 0L25 22L39 0Z'), stroke('M25 5V12', 6.5))
    stop = stroke('M25 6V12', 2.4)
    outer = join(stroke('M0 0H50M0 0L25 36L50 0M25 36L17 47H22L25 49L28 47H33L25 36', 1.25),
                 centre, stop, rect(0, 0, 50, 1.24), shape('M25 36L28 41L25 45L22 41Z'))
    return pathops.op(join(outer, left, reflect(left, 50)), rect(0, 0, 50, 50), pathops.PathOp.INTERSECTION)


def outline(key):
    p = {'370': net, '371': curled, 'striped': stripe, 'chain': chain}[key]()
    if key == 'striped':
        p = pathops.op(p, rect(0, 0, 25, 50), pathops.PathOp.INTERSECTION)
    result = pathops.Path()
    for contour in p.contours:
        if contour.area > (26 if key.isdigit() else 2.45):
            result.addPath(contour)
    result.simplify()
    return result


def drawing(key):
    p = outline(key)
    x, y, right, bottom = p.bounds
    scale = 1760 / max(right-x, bottom-y) if key.isdigit() else 32
    lsb = 60 if key.isdigit() else 0
    pen = CubicPen(None, ntos=lambda v: str(round(v*32)/32))
    p.draw(TransformPen(pen, (scale, 0, 0, -scale, lsb-x*scale,
                              800+(bottom+y)*scale/2)))
    return dict(path=pen.getCommands(), advance_width=round(2*lsb+(right-x)*scale),
                preserve_commands=True, preserve_coordinates=True)
