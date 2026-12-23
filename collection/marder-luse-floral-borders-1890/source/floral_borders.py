"""Chicago pica borders, measured downwards on a 100-unit body."""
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


def body(key):
    n = int(key[:3])
    axis = 50 if n < 150 else 67
    corner = key.endswith('c')
    width = 100 if corner else 50 if key == '149s' else 150
    end = 85 if key in ('151c', '152c') else 100
    start = 100-end if corner else 0
    end = end if corner else width
    base = shape(f'M0 {axis-3.5}H{end}v7H0Z')
    if corner:
        x = 100-axis
        base = join(base, shape(f'M{x-3.5} {start}h7V100h-7Z'))
        if start:
            base = join(base, circle(94, axis, 6), circle(x, 6, 6))
    return base, width


def crown():
    return shape('M0 0C-8 0-15-6-15-14C-15-21-11-25-7-27'
                 'Q-14-34-11-37Q-8-39-4-34Q0-48 4-34'
                 'Q15-42 12-34L7-28C20-22 19-3 0 0Z')


def bud(x, y, angle, s=1):
    a = s * math.cos(math.radians(angle))
    b = s * math.sin(math.radians(angle))
    return crown().transform(a, b, -b, a, x, y)


def sprig_147():
    return join(bud(38, 35.5, -48, .99), bud(74, 64, -136, 1.04),
                stroke('M32 28Q49 51 72 50M72 68Q87 51 110 49', 4.4),
                stroke('M125 50Q139 51 132 59Q129 66 132 69', 6),
                shape('M94 50Q90 40 72 36L87 25Q83 11 65 0'
                      'Q89 0 107 14Q113 4 132 4L129 25Q130 29 147 29'
                      'Q141 43 113 42L105 50Z'))


def corner_147():
    return join(bud(60, 38, 44, 1.02),
                stroke('M50 50L70 30', 4),
                stroke('M50 28V10C50 2 39 2 36 8', 7),
                stroke('M72 50H90C96 50 96 60 93 62', 7),
                circle(36, 8, 4.6), circle(93, 62, 4.6),
                shape('M17 50Q23 47 19 37C15 27 33 27 26 16'
                      'C42 18 37 38 28 43L25 50Z'),
                shape('M50 74Q56 75 61 69C73 60 81 64 85 73'
                      'C78 70 77 82 67 80Q60 77 50 81Z'))


def sprig_148():
    petals = [circle(93+22*math.cos((i+.5)*math.pi/5),
                     79+15.5*math.sin((i+.5)*math.pi/5), 4.5)
              for i in range(10)]
    return join(shape('M0 0Q27 1 49 15Q61 9 75 11L68 27'
                      'Q77 40 56 40L50 39L13 40Q8 40 14 31L23 22Z'),
                stroke('M33 36Q45 44 42 50M48 36Q57 50 80 50'
                       'M111 50Q99 52 102 65', 5.2),
                circle(93, 80, 6.4).transform(1.15, 0, 0, .84, -13.95, 12.8),
                *petals)


def corner_148():
    return join(shape('M35 50Q52 44 49 38L44 36L53 27L49 10L67 17'
                      'Q82 5 99 1Q94 16 81 33L88 44L70 41L65 54'
                      'L58 47Q51 53 50 64Z'),
                stroke('M31 50Q18 49 20 37M50 69Q50 81 62 79', 6),
                stroke('M28 70L53 45', 2.9), circle(25, 74, 6),
                *(circle(x, y, 5.1) for x, y in
                  [(11, 65), (7, 77), (13, 87), (23, 92), (35, 90)]))


def teeth(hand):
    return join(*(shape(f'M{x-12} 50L{x+8} 42V58Z')
                  for x in [18.75, 56.25, 93.75, 131.25])).transform(
                      hand, 0, 0, 1, 150 if hand < 0 else 0, 0)


def sprig_149():
    return join(teeth(-1),
                shape('M44 9C60-9 63 11 72 13Q78 0 96 22Q88 34 80 39'
                      'Q73 36 72 29Q59 47 50 34Q31 47 18 32Q0 20 19 6'
                      'Q33-7 44 9Z'),
                stroke('M82 14L119 50M34 69L57 51M84 81Q87 58 106 51', 4),
                shape('M20 71Q26 61 37 65Q49 73 33 86Q33 78 20 71Z'),
                shape('M86 81Q74 66 71 79L62 85Q69 95 86 81Q90 97 120 97'
                      'C136 96 107 64 86 81Z'))


def corner_149():
    return join(stroke('M50 24Q49 8 58 3.5M74 50Q92 51 96 43', 6),
                stroke('M49 50L76 24M6 50L15 34M50 97L63 84', 3.5),
                shape('M6 23Q10 24 24 28Q27 38 10 40Q4 36 6 23Z'),
                shape('M58 87Q66 68 74 78L77 92Q72 96 58 87Z'),
                shape('M66 34C56 17 78 10 87 4C101-4 102 16 88 26'
                      'C86 42 72 40 66 34Z'),
                shape('M16 50L36 42V58ZM83 50L64 57V43Z'
                      'M50 12L42 22L50 39ZM50 59L41 65L50 86Z'))
def sprig_150():
    return join(stroke('M7 9C-2 38 77 52 113 67', 3.4),
                stroke('M21 15Q10 24 18 28M35 22Q22 26 34 38'
                       'M52 27Q37 36 47 42M73 28Q55 39 68 50'
                       'M95 35Q74 43 93 60', 2.9),
                circle(8, 9, 4.4), circle(21, 14, 5.1),
                shape('M39 12Q25 20 29 26Q33 31 43 18Z'
                      'M53 15C31 34 51 42 63 23L59 23L59 18Z'
                      'M72 16C41 52 79 38 84 25L79 23L77 18Z'
                      'M92 17C69 49 91 59 108 27L102 25L101 21L97 22Z'),
                shape('M124 68C98 47 126 6 142 22'
                      'C124 13 141 53 123 53Q123 61 137 67Z'),
                shape('M132 67C119 73 92 75 57 96Q105 99 132 67Z'))


def corner_150():
    return join(shape('M33 0Q19 63 33 67Q47 63 33 0Z'
                      'M33 67Q46 54 100 67Q46 80 33 67Z'),
                stroke('M33 67L97 4', 4.7),
                stroke('M43 57Q62 42 55 25M56 45Q67 39 76 48'
                       'M67 34Q79 21 75 10M70 31Q82 20 94 27', 3),
                circle(75, 8, 4.4), circle(94, 26, 4.4), circle(95, 5, 4.8),
                shape('M57 30C45 25 52 18 42 8L52 9L60 5Q66 21 57 30Z'
                      'M70 43C78 33 91 41 95 43L90 47L93 55Q74 53 70 43Z'))


def sprig_151():
    leaves = []
    # The droplets meet the same stem at different angles on each side.
    for x, y, r, t in [(7, 7, 3.9, .14), (14, 15, 4.0, .23),
                       (22, 24, 4.2, .34), (32, 30, 4.7, .43),
                       (44, 34, 5, .54), (60, 41, 5.5, .68),
                       (77, 47, 6.1, .81), (96, 51, 6.5, .92),
                       (8, 25, 3.9, .24), (12, 37, 4.7, .35),
                       (23, 50, 5.1, .53), (34, 63, 5.1, .67),
                       (54, 71, 5, .88), (72, 77, 5.2, .995)]:
        u = 1-t
        dx = 6*u**3+60*t*u*u+141*t*t*u+84*t**3-x
        dy = 7*u**3+132*t*u*u+144*t*t*u+67*t**3-y
        length = math.hypot(dx, dy)
        a, b = dy/length, -dx/length
        leaf = shape(f'M0 {length}Q{-r} {r} {-r} 0'
                     f'C{-r} {-1.4*r} {r} {-1.4*r} {r} 0'
                     f'Q{r} {r} 0 {length}Z')
        leaves.append(leaf.transform(a, b, -b, a, x, y))
    return join(stroke('M6 7C20 44 47 48 84 67', 3.4),
                stroke('M104 67C87 74 93 89 105 88C115 87 111 73 103 78'
                       'C96 84 104 98 115 96C123 95 134 72 141 85', 2.55),
                *leaves)


def corner_151():
    return stroke('M34 67L50 51C36 39 44 20 61 37'
                  'C76 54 65 65 50 51C35 37 61 11 74 24'
                  'C88 38 76 47 64 34C50 20 73 8 82 17'
                  'C94 29 82 32 75 23C64 8 79 5 84 12'
                  'C91 19 95 15 91 9Q87 1 98 3', 3.45)


def sprig_152():
    return join(bud(57, 25, -79, 1.14),
                shape('M56 15Q60 2 51 2Q50 10 42 15'
                      'M42 25L38 45L55 30Z'),
                stroke('M46 21Q68 24 89 42Q112 64 126 67', 3.9),
                shape('M95 49C73 24 90-2 107 6C96 10 111 29 94 34'
                      'Q90 39 95 49Z'),
                shape('M88 39C74 31 48 34 46 59C49 46 74 66 77 41Q79 37 88 39Z'),
                stroke('M134 67C123 64 123 48 130 45M127 67C111 77 106 86 113 93', 6.8),
                circle(130, 45, 4.3), circle(113, 93, 4.8))


def corner_152():
    return join(bud(61, 38, 45, 1.08),
                shape('M41 59L54 35L62 37L62 45Z'),
                stroke('M50 50L70 30', 3.3),
                shape('M38 43L44 17Q51 16 47 24Z'
                      'M56 61L79 51Q81 56 75 56Z'))


def sprig_153():
    return join(stroke('M14 49C-17 31 20 7 51 22C74 34 99 62 113 67M78 51L94 53', 3.8),
                shape('M1 43Q7 43 22 39Q10 66 1 43Z'),
                shape('M105 62C88 25 128 24 109 4'
                      'C140 10 128 49 110 53Q108 55 113 67Z'),
                shape('M94 54Q80 50 72 55C59 65 53 48 41 54'
                      'Q56 31 89 53Z'),
                shape('M105 65C84 56 63 66 58 76Q49 94 40 96'
                      'C60 105 91 89 101 72Z'),
                *(circle(x, y, r) for x, y, r in
                  [(10, 16, 4), (25, 10, 5.1), (42, 9, 5.7), (58, 15, 5.3),
                   (16, 33, 3.2), (25, 29, 3.7), (38, 30, 4.7), (52, 35, 5)]))


def sprig_154():
    return join(bud(46, 48, -45, 1.25),
                stroke('M39 44Q57 59 76 67M100 29Q108 53 128 67', 4.2),
                shape('M108 48C101 4 66-3 69 18Q70 23 74 21'
                      'C68 6 86 1 88 17Q89 33 106 39Z'),
                shape('M102 51C99 41 79 28 65 48C76 41 81 64 98 49'
                      'Q106 49 122 64Z'),
                shape('M117 60Q116 38 129 36C140 35 136 19 150 18'
                      'C124 14 114 28 117 60Z'),
                shape('M120 67Q106 74 82 78C62 75 62 101 39 87'
                      'C50 104 80 100 86 86Q91 79 120 71Z'))


def outline(key):
    base, _ = body(key)
    parts = {
        '147': sprig_147, '147c': corner_147,
        '148': sprig_148, '148c': corner_148,
        '149': sprig_149, '149c': corner_149,
        '149l': lambda: teeth(1),
        '149s': lambda: shape('M6 50L33 42L44 50L17 58Z'),
        '150': sprig_150, '150c': corner_150,
        '151': sprig_151, '151c': corner_151,
        '152': sprig_152, '152c': corner_152,
        '153': sprig_153, '154': sprig_154,
    }
    ink = join(base, parts[key]())
    result = pathops.Path()
    for contour in ink.contours:
        if contour.area > 4:
            result.addPath(contour)
    return result


def drawing(key):
    _, width = body(key)
    pen = CubicPen(None, ntos=lambda v: str(round(v*32)/32))
    outline(key).draw(TransformPen(pen, (16, 0, 0, -16, 0, 1600)))
    return dict(path=pen.getCommands(), advance_width=width*16,
                preserve_commands=True, preserve_coordinates=True)
