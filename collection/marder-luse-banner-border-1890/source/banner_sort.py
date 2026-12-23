"""Parts of the Banner Border on page 446. Use scan axes until the final fit."""
import math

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


def price():
    # Follow the small end from the horizontal into the four waves.
    return join(stroke('M5 36H23C31 36 34 44 38 38'
                       'C42 28 47 34 51 38Q59 46 58 35'
                       'C57 25 63 24 69 33C75 43 84 52 84 40'
                       'C83 29 75 15 83 14Q92 13 105 37', 4),
                shape('M96 5Q96 2 100 6Q111 39 116 58'
                      'Q116 62 112 59L102 34L105 36Z'))


def tassel():
    rim = shape('M8 97Q41 94 72 97Q76 102 70 114H10Q4 103 8 97Z')
    ring = join(stroke('M27 9C8 42 65 45 54 9', 5.3),
                stroke('M27 18Q39 27 52 17', 3.5),
                shape('M24 26Q42 33 56 24L48 38H31Z'))
    neck = shape('M33 36Q32 77 7 97H14Q36 78 37 36Z'
                 'M42 36Q44 80 66 97H74Q48 69 48 36Z'
                 'M41 54Q45 72 46 85Q38 74 41 54Z'
                 'M47 63L60 86L49 82Z')
    foot = shape('M10 112Q-1 156 15 206H67Q81 159 70 112Z')
    channels = []
    for i in range(4):
        x = 13+15*i
        bend = (i-1.5)*3
        channel = shape(f'M{x} 117Q{x+bend} 156 {x+2} 201'
                        f'L{x+10} 199Q{x+10+bend} 154 {x+10} 117Z')
        for j in range(7):
            y = 122+j*11
            u = x + 1.3 + bend*.43
            channel = subtract(channel,
                               shape(f'M{u-5} {y+1}l11-3-7 8h-4Z'))
        channels.append(channel)
    return join(ring, neck, subtract(rim, shape('M12 101H68L66 106H14Z')),
                subtract(foot, *channels))


def edge_link():
    body = shape('M6 6L11 4Q13 13 22 17Q35 21 22 40'
                 'L21 52Q21 56 33 65Q47 73 33 92'
                 'C38 110 17 112 11 123L6 123Z')
    return subtract(body, shape('M13 17L17 15L21 20L15 24Z'
                                'M10 32Q14 24 23 24Q27 28 18 43'
                                'L17 50Q9 50 10 32Z'
                                'M11 63Q15 56 22 60Q41 69 32 84'
                                'L27 78Q12 89 10 79Q8 68 16 65Z'
                                'M11 97Q16 82 27 87Q31 101 12 110Z'))


def fringe():
    # The advance is one hundred units. Opposite hands form a scallop.
    top = shape('M0 0Q66 6 100 20V26Q48 14 0 9Z'
                'M0 15Q57 30 100 30V36Q57 35 0 21Z'
                'M0 52Q47 69 100 71V74Q46 73 0 55Z'
                'M0 61Q47 81 100 80V94Q47 95 0 75Z')
    parts = [top, circle(22, 46, 8.5), circle(75, 56, 8.5)]
    for i, depth in enumerate([0, 6, 10, 12]):
        x = 3+25*i
        y = 79+depth
        wave = f'M{x} {y-3}'
        for j in range(6):
            wave += 'c22 0 22 26 0 26'
        parts += [stroke(wave, 5.5),
                  shape(f'M{x} {y-5}H{x+13}Q{x+28} {y+11} {x+6} {y+20}'
                        f'Q{x+18} {y+4} {x} {y+2}Z')]
    return join(*parts)


def twist(x, y):
    return subtract(shape('M-11-5Q-9-20 3-15Q15-11 12 1'
                          'Q8 16-3 14Q-15 12-11-5Z'),
                    shape('M-7-5Q-6-15 3-10C16-6-5 4-6 9Q-8 5-7-5Z')
                    ).transform(1, 0, 0, 1, x, y)


def finial():
    # No. 20 on the left and a reflection of No. 21 on the right.
    nose = subtract(shape('M4 105Q27 101 42 80L60 98V111L42 126Z'),
                    shape('M17 104L42 86L55 100L38 98Z'))
    band = subtract(shape('M58 55Q58 41 70 41H96V161H68Q59 161 58 147Z'),
                    shape('M64 59Q64 46 73 46H92V154H71Q64 154 64 140Z'))
    lip = shape('M93 42Q98 20 128 5V200Q94 183 93 161Z')
    lip = subtract(lip, shape('M98 42Q101 27 123 12V189Q101 177 98 155Z'))
    shank = shape('M124 12Q184 124 280 42H302V163H280'
                  'C278 97 152 98 130 195L123 196Z')
    shank = subtract(shank,
                     shape('M129 29Q188 120 278 53V117'
                           'Q176 79 129 147Z'),
                     shape('M130 155C160 100 230 100 278 125V132C232 105 160 104 130 168Z'),
                     shape('M285 47H297V155H285Z'))
    lines = stroke('M81 69V153M116 68V182M134 64V136M135 46Q149 73 175 80', 3)
    cord = [twist(x, y) for x in (211, 235) for y in (76, 101, 126)]
    cord.extend(twist(190, y) for y in (130, 155, 180))
    cord.extend(twist(235, y) for y in (151, 176))
    lines = join(lines, shape('M179 178H187V200H179Z'
                              'M196 175H202V200H196Z'
                              'M223 176H230V200H223Z'
                              'M239 176H246V200H239Z'))
    shank = subtract(shank, shape('M202 64H245V135H224V137H202V137H181V119H202Z'))
    return join(nose, band, lip, shank, lines, *cord)


def crest():
    # The clearer halves of the two returns supply the hairlines.
    head = subtract(circle(260, 20, 15), circle(260, 20, 11))
    heart = stroke('M260 18C251 29 283 27 260 42', 3)
    left = join(shape('M260 52Q249 28 239 39Q238 28 254 29L260 38Z'),
                shape('M260 158L260 43Q241 42 230 56'
                      'C249 45 254 70 248 88Q214 107 222 126'
                      'L239 115Q237 133 214 146L177 160H255'
                      'L248 149L260 134Z'),
                stroke('M245 48Q218 41 213 58C207 81 240 80 236 57'
                       'C231 41 204 51 205 67Q206 81 225 81Q242 81 240 58', 5),
                shape('M221 42C182 58 219 98 233 61Q237 47 230 41Z'),
                stroke('M222 88C184 105 192 67 170 64'
                       'C143 60 154 92 178 82C193 77 169 58 165 73'
                       'C159 91 205 108 191 129Q176 149 166 128', 5),
                shape('M156 73Q152 94 151 116L178 120'
                      'Q189 124 169 134Q197 159 206 96L198 72L193 84Q166 49 156 73Z'),
                stroke('M254 102C260 173 144 181 154 121'
                       'C155 106 173 111 180 119', 4),
                stroke('M156 120Q104 85 88 143Q91 177 140 156'
                       'C160 128 108 119 107 148Q110 160 124 148', 4),
                shape('M106 154C120 155 109 141 118 134Q148 119 145 158'
                      'Q134 148 125 160Z'),
                stroke('M110 112L85 111Q87 133 81 155Q67 133 39 151'
                       'C-2 170-1 120 22 130Q33 134 22 143', 4),
                circle(19, 143, 5),
                shape('M45 149Q60 134 55 116L72 116Q59 126 63 143Z'))
    incisions = [shape(f'M{x} {y}l2-2v{h}l-2 2Z') for x, y, h in [
        (119, 140, 11), (129, 136, 9), (135, 137, 11), (159, 93, 16),
        (166, 90, 20), (172, 96, 16), (180, 100, 14), (186, 94, 19),
        (196, 92, 28), (199, 104, 17), (189, 122, 13), (232, 102, 9),
        (244, 98, 15), (251, 105, 9), (247, 131, 8), (215, 51, 18),
        (222, 48, 16), (228, 50, 10), (164, 68, 10), (178, 69, 10)]]
    half = subtract(left, *incisions)
    return join(half, half.transform(-1, 0, 0, 1, 520, 0), head, heart)


def outline(key):
    p = {'14': tassel, '15': edge_link, '16': fringe, '20': finial,
            '22': crest, 'price': price}[key]()
    result = pathops.Path()
    for contour in p.contours:
        if contour.area > 10:
            result.addPath(contour)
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
