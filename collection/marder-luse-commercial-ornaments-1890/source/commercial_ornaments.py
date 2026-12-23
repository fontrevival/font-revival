"""Commercial Characters, Nonpareil Combinations and Logotypes. Coordinates follow the native crops."""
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


def coil():
    return join(stroke('M10 9Q8 11 11 11Q13 11 13 9C13 5 7 6 7 10'
                       'C7 17 17 15 17 9C17 2 5 2 5 10', 1.55)
                .transform(-1, 0, 0, 1, 22, 0),
                shape('M16.26 9L15.6 50Q15.4 53 16.88 53Q18.2 53 18.2 50L17.72 9Z'),
                circle(12, 9.7, 1.32))


def pin():
    head = join(circle(10, 6.2, 2.66),
                shape('M7.7 7Q9.2 10 7.7 12Q10 14 12.3 12Q10.8 10 12.3 7Z'),
                stroke('M10 11C3 12 4 16 7 17Q10 19 10 24Q10 19 13 17'
                       'C16 16 17 12 10 11M10 22V31M10 46V51', 1.72),
                circle(10, 13.5, 1.7), circle(10, 24, 2.2), circle(10, 51.3, 2.1))
    body = shape('M10 30C3 30 8 43 10 48C12 43 17 30 10 30Z')
    return join(head, subtract(body, shape('M10 43Q6.4 36 10 37Q13.6 36 10 43Z'
                                           'M8.6 32H11.4V33.3H8.6Z'
                                           'M8.7 34.5H11.3V35.7H8.7Z')))


def spring():
    parts = [stroke('M17 6C11 7 21 12 20 17L24 56C26 64 16 66 13 69'
                    'C-1 81 6 109 19 102C24 98 18 93 15 99L14 102'
                    'M14 68C35 63 31 96 16 84C30 81 18 61 12 70'
                    'M7 82Q5 94 13 90M16 67Q26 67 28 63', 1.75),
             circle(17, 5.8, 2.1), circle(13, 90, 1.9), circle(28, 63, 1.65),
             circle(13.5, 102, 1.6)]
    for i in range(5):
        x, y = 20+i*.9, 17+i*7.8
        left, h = x-7-1.8*i, 6+.42*i
        parts.append(stroke(f'M{x} {y} C{left} {y+1} {left-1} {y+h+1} {x-3} {y+h}'
                            f'Q{x+4} {y+h-2} {x-.22} {y-.94}', 1.36))
    return join(*parts)


def pennant():
    curl = stroke('M12 101V18C3 0 24 5 12 10M6 18Q12 16 26 17H46'
                  'C58 17 54 1 47 7M26 17C33 6 20 2 21 10', 1.82)
    roll = shape('M24 18C52 14 54 43 31 40C21 39 17 32 24 24Q31 32 34 24Q32 20 24 18Z')
    roll = subtract(roll, shape('M23 28L25 29L24 36Q21 33 23 28Z'
                                'M27 30L29 30V38L26 37Z'
                                'M31 30L34 27V38H31Z'
                                'M36 22L39 23V37L36 38Z'
                                'M41 24Q46 30 41 36Z'))
    stripe = shape('M11 19Q6 17 6 10Q6 15 6 20L10 20L9 99L11 100Z'
                   'M12 46Q15 63 34 71Q15 60 12 46Z'
                   'M13 40Q18 48 29 51Q19 47 13 40Z'
                   'M13 40Q15 52 29 58Q18 50 13 40Z'
                   'M12 41Q13 53 22 59Q16 51 12 41Z')
    flags = stroke('M32 19C7 10 3 47 36 46Q22 62 44 67Q23 83 11 44'
                   'M11 53C16 69 27 73 24 93L19 89Q15 98 7 102', 2)
    return join(curl, roll, stripe, flags, circle(12, 9, 2.45), circle(21, 9, 2.3),
                circle(47.5, 8.3, 2.6), circle(7, 101, 2.54), circle(11, 39, 2.6),
                shape('M18 71Q28 81 24 94L22 88Q23 81 18 76Z'))

def twin(p, width):
    return join(p, reflect(p, width))


def crest():
    # The hatched rolls and their pointed lower spurs meet in a central drop.
    scroll = stroke('M54 5Q44 18 32 20Q30 1 16 4Q2 4 6 28C10 52 41 50 41 17'
                    'Q40 4 35 5M31 43C8 44 9 7 15 5M24 42Q16 26 21 5'
                    'M20 20Q32 18 29 25Q27 33 14 31M28 28Q22 22 25 31'
                    'M20 32Q26 38 30 32M21 33Q25 40 30 35', 1.25)
    tail = stroke('M16 58Q7 61 13 66C30 74 46 52 54 44M14 65Q35 61 45 34'
                  'L54 5M24 40Q34 57 25 78L28 91M26 76L21 72M28 91Q28 97 31 90'
                  'M54 42L45 35L43 39M6 5Q12 13 19 5', 1.6)
    cuts = stroke('M12 8L12 36M8 8L8 33M16 5L17 30M29 55L29 64M33 52L34 62'
                  'M37 48L39 58M42 41L44 54M46 36L48 51M51 37L51 47', 1.35)
    foot = stroke('M54 68C54 93 27 84 35 68Q45 60 48 72L42 72Q37 79 45 84'
                  'M38 67L38 80M42 66L42 72M54 69L54 60L48 54L54 47'
                  'M49 82Q46 91 54 94', 1.74)
    terminals = join(*(circle(x, y, r) for x, y, r in [
        (6, 6, 2.05), (35.5, 5.5, 2.2), (15.5, 57, 2.3), (21, 72, 2.1),
        (25, 78, 1.9), (26, 84, 2.2), (27.5, 91, 2.64), (31, 90, 1.93)]))
    pair = twin(join(scroll, tail, cuts, foot, terminals), 108)
    stem = shape('M54 4L50 20Q54 17 58 20ZM54 23Q49 31 54 36Q59 31 54 23Z'
                 'M50 32H58L54 40ZM54 58L58 64H50Z')
    hole = shape('M54 26Q52 31 54 32Q56 31 54 26Z')
    return join(pair, subtract(stem, hole), circle(54, 64, 2.3),
                stroke('M54 58V73', 2), circle(54, 86, 2.38),
                subtract(shape('M54 48L60 54L54 61L48 54Z'), circle(54, 54, 2.4)),
                circle(54, 98, 4.7))


def fountain():
    leaf = stroke('M42 32Q30 32 30 42Q30 52 42 53'
                  'M29 44Q17 30 8 39C2 45 8 55 16 53'
                  'Q11 42 21 41Q26 45 24 52M21 48Q23 43 28 44L32 44'
                  'M31 39Q28 14 24 20L20 24Q27 26 31 41'
                  'M34 9Q39 7 36 24L37 46M10 39L11 52M15 37L15 44', 1.94)
    body = shape('M20 43Q22 46 20 52Q18 48 20 43ZM15 40Q20 37 22 42Q15 40 16 49Z'
                 'M28 43Q34 42 36 49Q41 50 42 42V54Q33 54 28 43Z'
                 'M33 24L36 19L38 24L35 27Z')
    return join(twin(join(leaf, body, circle(26.8, 17.1, 2.25),
                          circle(18.6, 26, 2.05), circle(35, 9, 2)), 84),
                stroke('M42 6V26', 1.8), circle(42, 6, 2.4),
                circle(42, 26, 2.2), circle(42, 37, 1.73))


def pendant():
    fan = shape('M5 17C5 1 16 1 19 11Q24 10 30 4L30 15Q26 12 28 8'
                'C24 12 23 23 11 25Q4 25 5 17Z')
    holes = shape('M9 8L9 19Q6 12 9 8ZM12 8Q19 5 17 13Q10 15 12 8Z'
                  'M12 16L14 16L15 20L12 19ZM16 15L18 15L18 18L16 19Z'
                  'M20 13L24 12C24 18 18 24 12 22Q21 20 20 13Z')
    lobe = shape('M7 32C24 34 24 19 30 7V32Q20 35 12 38Q7 43 7 32Z')
    ribs = shape('M18 33L21 29L20 35L18 35ZM22 27L25 23L25 33L22 34Z'
                 '')
    curve = stroke('M12 24Q14 31 8 35Q5 37 5 32'
                   'M13 35Q20 44 30 34L30 7M22 11L21 6'
                   'M13 36C5 56 15 53 15 50M10 42L7 43', 2.45)
    tail = shape('M16 39Q22 44 30 35V53L27 47C20 50 14 49 16 39Z')
    slots = shape('M19 42L21 43V46H19ZM23 43L25 42L26 45L23 46Z'
                  'M28 42L30 39V49L28 47Z')
    half = join(subtract(fan, holes), subtract(lobe, ribs), curve, subtract(tail, slots),
                circle(21, 6, 1.8), circle(5.8, 33, 1.92), circle(13, 50, 2.3))
    return subtract(twin(half, 60), shape('M30 13C25 14 27 24 30 27C33 24 35 14 30 13Z'
                                          'M30 41L32 47L30 49L28 47Z'))

def striped(d, start, count, spacing, width, reverse=False):
    body = shape(d)
    field = stroke(d, width)
    bands = []
    for i in range(count):
        y = start + i*spacing
        bands.append(shape(f'M0 {y}H122V{y+width}H0Z'))
    ink = join(*bands)
    if reverse:
        ink = ink.transform(0, 1, 1, 0, 0, 0)
    return join(field, pathops.op(body, ink, pathops.PathOp.INTERSECTION))


def spray():
    leaves = [
        striped('M26 16Q33 0 52 6Q42 8 47 12Q42 22 52 29Q30 32 26 16Z', 8, 5, 4, 1.4),
        striped('M53 31Q58 40 63 36Q74 41 74 32C84 50 72 67 59 56Q50 50 53 31Z',
                39, 5, 4, 1.58),
        striped('M30 32C18 35 27 54 36 46C26 57 9 44 14 35Q17 27 30 32Z', 32, 5, 4, 1.52),
        striped('M34 52Q44 61 50 51C57 66 47 73 37 66Q31 60 34 52Z', 59, 3, 3.9, 1.73),
        striped('M15 67Q20 51 31 54Q34 60 15 67Z', 56, 3, 3.65, 1.42)]
    blade = join(stroke('M53 29Q60 5 76 5Q76 23 53 29Z', 1.8),
                 shape('M66 8L63 19L73 12L76 5Z'), circle(63, 19, 1.58))
    tail = stroke('M53 29Q50 35 45 37M53 29Q30 29 26 15C18-4 5 11 16 11Q15 16 10 14'
                  'M13 6Q8 10 9 16Q9 22 7 20M10 12Q9 15 6 12'
                  'M67 59Q78 62 76 74Q72 71 69 75M76 74Q69 64 65 77M76 74Q74 71 71 77'
                  'M25 32Q25 24 21 22'
                  'M35 47L5 77M30 52Q21 52 12 54M34 49Q31 59 31 69'
                  'M51 64Q61 59 58 65M35 48Q42 47 52 53M43 46Q50 48 53 55M25 31Q31 32 39 38', 1.58)
    knot = subtract(shape('M36 35Q41 37 48 35Q46 40 48 47Q39 44 34 49Q37 42 36 35Z'),
                    circle(41.5, 40.8, 2.3))
    return join(*leaves, blade, tail, knot, *(circle(x, y, r) for x, y, r in [
        (7, 20, 2.3), (6, 12, 2), (10, 6, 1.6), (21, 22, 1.9), (12, 54, 1.6),
        (31, 68, 1.7), (12, 71, 2.2), (58, 65, 2), (69, 75, 2), (65, 77, 2),
        (71, 77, 1.6)]))


def bough():
    leaves = [
        striped('M48 17Q58 0 79 10Q69 11 75 16Q65 20 80 30Q52 33 48 17Z', 10, 5, 4, 1.65),
        striped('M80 30Q84 45 90 38Q103 43 98 32C117 52 94 79 82 53Q79 42 80 30Z',
                42, 6, 4.1, 1.85),
        striped('M55 34C46 47 54 52 57 51Q38 61 34 48Q29 28 55 34Z', 33, 6, 4, 1.61),
        striped('M53 56Q71 67 75 54C87 74 65 81 54 67Z', 62, 4, 3.8, 1.75),
        striped('M30 79Q33 61 50 59Q47 72 30 79Z', 63, 4, 3.58, 1.66)]
    blade = join(stroke('M80 29Q86 3 104 6Q103 26 80 29Z', 2),
                 shape('M97 6L89 19L104 13V6Z'), circle(89, 19, 2.36))
    tail = stroke('M79 30C49 34 48 4 34 6C21 7 22 20 32 17C35 28 19 28 20 14'
                  'M28 7Q17 16 12 8M22 11Q19 25 12 28M22 12Q14 27 6 13Q6 9 9 13'
                  'M49 32Q46 30 42 28M94 64C115 78 97 91 95 79Q94 73 89 79Q84 86 98 90'
                  'M98 89Q102 85 102 78M98 89Q88 91 96 101M99 89Q106 97 103 91M98 90Q84 86 82 95'
                  'M51 58L15 96M51 57L25 61M51 57L49 83M54 35Q60 37 64 36M76 34Q78 33 80 29M47 36Q45 30 39 23'
                  'M57 49Q49 53 48 60M60 50Q51 50 56 63M74 58Q88 53 85 61', 2.1)
    knot = subtract(shape('M59 33Q69 37 77 32Q74 40 78 51Q65 44 60 53Q63 42 59 33Z'),
                    circle(69.2, 41, 3.65))
    return join(*leaves, blade, tail, knot, *(circle(x, y, r) for x, y, r in [
        (8, 13, 2.7), (15, 7, 2.27), (13, 29, 3.05), (39, 23, 2.7), (24, 61, 2.7),
        (49, 82, 2.55), (26, 84, 3.27), (85, 61, 2.6), (82, 95, 2.53), (96, 101, 3),
        (103, 92, 2.26)]))


def flares():
    return shape('M5 4C28 18 83 18 106 4V37C83 23 28 23 5 37Z')


def the_large():
    # No. 130. The base of O continues into the rising flourish.
    o = subtract(shape('M6 88L18 73L32 85V126L17 138L6 128Z'),
                 shape('M16.5 86L21.3 91V124L16.5 120Z'))
    f = shape('M34 74L42 63L57 66V83L48 78V92L53 90V101L48 104V124'
              'L39 126L36 119V106L32 109V97L36 95V78Z')
    t = shape('M65 73Q65 49 78 40L95 50L90 62L80 55L84 92L75 96L72 86'
              'L71 60Q69 69 65 73Z')
    h = shape('M88 41L99 25L100 45Q103 51 110 44V32Q109 5 79 17'
              'Q106-1 116 23L120 69L112 71L110 52Q107 55 101 54'
              'L103 78L94 81L91 46Z')
    e = shape('M119 24L139 12L151 20V34H147L137 23L132 25L134 41'
              'L141 37L143 46L135 48L136 58L141 60L148 50L151 64'
              'L141 62L129 68L124 65Z')
    top = join(stroke('M18 44C14 59 32 67 65 36L87 15Q74 20 62 16'
                      'C43 21 39 34 34 27M60 16Q71 30 38 43', 4.25),
               circle(19, 43, 4.6), circle(34, 27, 4.29), circle(59, 12, 4.9))
    base = join(stroke('M17 130C12 146 30 154 48 144Q67 133 93 105'
                       'C117 77 145 69 149 87M88 111Q121 89 136 110'
                       'M88 111C112 148 76 161 71 144Q68 132 80 136'
                       'M96 116Q115 116 122 130', 4.6),
                shape('M45 146Q60 114 86 111Q66 139 45 146Z'),
                circle(149, 88, 5), circle(136, 109, 5.5), circle(121, 129, 5),
                circle(80, 137, 4.7))
    return join(o, f, t, h, e, top, base)


def the_small():
    # The tall T occupies most of the centre, separating of from he.
    o = subtract(shape('M10 72L19 63L26 69V84L18 91L10 87Z'),
                 shape('M16 71L20 72V84L16 82Z'))
    f = shape('M28 36L32 30L41 33V42L33 39V52L38 49L38 56L34 59V81L28 85V61'
              'L24 63V55L28 54Z')
    left = stroke('M34 27C4-9-4 49 18 38Q26 35 19 31L12 38L15 49'
                  'M10 27Q18 18 21 25M18 38L18 48', 4)
    spine = shape('M26 28Q39 19 48 14L53 20L50 81Q36 85 29 99H24L27 93L26 88'
                  'Q39 82 41 69L41 28L33 38Z')
    arm = stroke('M46 24C63 5 86 2 83 22Q82 35 72 31'
                 'Q66 27 74 24M83 16Q87 8 95 9', 5)
    h = shape('M58 28L66 19L66 49L73 45L80 51V66L75 71L72 67V53L66 55'
              'V71L59 74V56L55 57V50L59 49Z')
    e = subtract(shape('M80 45Q97 25 99 46L86 55Q91 64 97 52L99 63L87 67L80 63Z'),
                 shape('M86 44Q95 37 92 45L86 50Z'))
    foot = stroke('M29 94Q50 66 64 87C73 100 55 105 56 96'
                  'C58 92 65 98 74 85C85 75 99 92 91 95Q85 99 81 89'
                  'M74 85Q91 82 94 74M71 86Q88 92 87 101', 4)
    return join(o, f, left, spine, arm, h, e, foot,
                *(circle(x, y, r) for x, y, r in [(16, 26, 5), (10, 49, 4.3),
                  (96, 9, 3.8), (75, 27, 4.45), (56, 95, 3.8), (94, 73, 3.3)]))

def lettering():
    # The light gaps in the shadow also occur in the neighbouring No. 56.
    b = subtract(shape('M248 195C218 184 222 146 261 128C316 103 356 141 308 177'
                       'C348 197 303 249 262 230Q243 246 229 227Q229 211 242 224'
                       'Q251 221 252 179Q255 142 292 141Q283 127 254 148'
                       'Q230 171 248 195Z'),
                 shape('M283 144Q311 143 283 170L276 172Z'
                       'M270 186C302 176 294 216 267 219Q272 205 270 186Z'))
    first_o = subtract(shape('M340 164C370 115 418 160 384 202C352 242 317 206 340 164Z'),
                       shape('M357 172C370 134 381 149 368 183C352 228 342 211 357 172Z'))
    u = shape('M394 142L435 129L432 136L427 139Q420 183 427 183'
              'C442 183 449 130 434 133L435 129L469 117L469 125'
              'Q460 125 457 143C452 190 429 207 409 191'
              'Q400 183 404 159Q408 147 395 150Z')
    g = shape('M525 111L520 133L514 134C511 107 494 115 490 136'
              'C476 195 510 168 502 147L494 147L495 140L527 134L525 142'
              'L520 144L517 167L511 168L507 163C464 202 448 125 495 108'
              'Q506 103 516 110L521 106Z')
    h = shape('M528 104L570 101L569 108Q562 107 561 114L558 126L575 125'
              'L579 112Q580 106 574 107L575 101L610 99L608 106'
              'Q602 108 600 117L592 143Q590 150 598 151L596 157'
              'L560 158L562 152Q570 151 571 144L573 133L557 134'
              'L554 149Q555 154 561 154L558 159L523 163L525 156'
              'Q531 155 532 151L540 119Q543 111 529 111Z')
    t = shape('M617 101Q642 99 684 105L679 130L672 129'
              'Q676 113 661 111L648 151Q646 156 655 158L653 164'
              'L612 161L613 154Q623 155 626 147L638 109'
              'Q624 107 619 122L611 121Z')
    lower_o = subtract(shape('M507 221C508 197 562 180 555 212C550 242 503 259 507 221Z'),
                       shape('M524 228C524 213 547 188 540 211C538 222 524 243 524 228Z'))
    f = shape('M567 204L620 202L618 220L613 220Q612 207 593 209L589 219'
              'Q596 221 599 215L604 215L600 231L595 231Q595 224 587 225'
              'L585 234Q585 238 594 238L593 244L559 244L560 238'
              'Q567 238 569 233L577 214Q580 209 566 210Z')
    faces = join(b, first_o, u, g, h, t, lower_o, f)
    shadow = faces.transform(1, 0, 0, 1, 5, 6)
    rim = pathops.Path(faces)
    rim.stroke(4.1, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 3)
    rim.convertConicsToQuads(.06)
    rim.simplify()
    return join(faces, subtract(shadow, faces, rim))


def order():
    ribbon = shape('M111 161Q176 47 302 40Q387 32 440 75'
                   'Q357 34 265 58Q162 83 111 161Z'
                   'M316 39Q334 10 364 10Q326 16 324 44Z'
                   'M316 42C338 105 410 110 464 78C413 133 326 121 316 42Z'
                   'M475 38C564-32 694 46 704 92Q704 98 698 90C655 10 551 8 478 42Z'
                   'M465 74Q500 110 565 67Q509 92 465 74Z'
                   'M99 263C161 235 165 194 192 154Q249 74 329 100Q239 89 201 165Q144 266 99 269Z'
                   'M97 264Q136 260 199 157Q155 246 97 264Z'
                   'M331 310Q399 291 445 231Q412 292 340 312Z')
    scroll = stroke('M138 100C149 73 103 89 93 115C79 170 148 172 170 121'
                    'C191 72 149 73 162 68Q181 70 195 54Q195 77 211 85Q258 101 279 58'
                    'M113 154Q94 193 103 233C111 290 189 328 241 299'
                    'C266 285 264 248 240 252Q221 256 238 266'
                    'M99 265C39 292-11 238 17 200'
                    'C50 157 110 205 70 230C50 243 46 203 21 220'
                    'Q28 205 47 217Q53 201 70 212Q48 227 69 232'
                    'M166 169Q184 176 198 180M168 179Q182 177 191 156'
                    'M203 205Q216 236 186 248Q193 270 210 253'
                    'C211 284 174 263 186 294M439 75Q397 47 319 45'
                    'C319 9 372-3 380 30Q391 25 403 29C411-12 475 13 438 37'
                    'M458 85Q478 73 470 63Q458 53 459 66'
                    'C462 73 464 75 469 78M554 73Q597 43 641 77'
                    'M676 40Q664 6 687 21M556 72Q587 51 613 62'
                    'M337 238Q360 266 393 232L412 219M272 288C286 308 318 289 299 274'
                    'C347 258 282 237 286 280C288 312 356 321 401 285'
                    'Q425 267 442 235Q487 190 540 191'
                    'M445 284C425 264 417 310 454 305Q481 293 464 264'
                    'Q485 263 489 239C489 323 644 336 671 272'
                    'M532 301C567 301 563 276 582 291Q593 296 601 285'
                    'M612 193Q642 179 654 215C671 195 695 223 701 194', 5)
    beads = join(*(circle(x, y, r) for x, y, r in [
        (136, 101, 5.6), (162, 69, 5.4), (194, 54, 5.6), (168, 169, 6),
        (237, 264, 5.42), (437, 35, 5.2), (687, 20, 4.44), (445, 284, 5.23)]))
    ends = shape('M45 156Q61 146 69 134Q76 133 71 141Q55 165 45 156Z'
                 'M76 292Q83 296 100 289Q105 303 76 292Z')
    return join(ribbon, scroll, lettering(), beads, ends)


def outline(key):
    mark = {'1': crest, '2': spring, '3': fountain, '4': coil, '6': spray,
            '7': pendant, '8': pin, '9': pennant, '11': bough, 'flare': flares,
            '125': the_small, '130': the_large, '53': order}[key]()
    result = pathops.Path()
    for contour in mark.contours:
        if contour.area > (16 if key == '53' else .68):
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
