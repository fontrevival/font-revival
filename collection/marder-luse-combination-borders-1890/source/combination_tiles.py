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


def subtract(ink, opening):
    return pathops.op(ink, opening, pathops.PathOp.DIFFERENCE)


def inside(ink, boundary):
    return pathops.op(ink, boundary, pathops.PathOp.INTERSECTION)


def square(size):
    return shape(f'M0 0H{size}V{size}H0Z')


def quarter_turns(part, side=100):
    return join(part, part.transform(0, 1, -1, 0, side, 0),
                part.transform(-1, 0, 0, -1, side, side),
                part.transform(0, -1, 1, 0, 0, side))


def reflected(part, width=100):
    return join(part, part.transform(-1, 0, 0, 1, width, 0))


def radial_tile():
    # Three light faces in each quadrant. Their slant follows the print.
    faces = shape('M37.6 34.6 L37.6 7.1 L45.7 1.8Z '
                  'M39.7 35.4 L54.3 10.5 L72.7 2.3Z '
                  'M40.3 37 L64.6 21.4 L73.9 25.2Z')
    return subtract(square(75), quarter_turns(faces, 75))


def edge_hatching(width, height, spacing, count, weight, offset):
    return shape(' '.join(f'M0 {offset + i*spacing}H{width}v{weight}H0Z'
                          for i in range(count) if offset + i*spacing < height))


def lozenge_corner():
    dot = circle(11.5, 11.5, 5.3)
    hatch = shape(' '.join(f'M-2 {u+2} L{u+2} -2 h2.05 L-2 {u+4.05}Z'
                           for u in [3.1+5*i for i in range(9)]))
    corner = inside(join(dot, hatch), square(100))
    rule = stroke('M50 1.5L98.5 50 50 98.5 1.5 50Z', 2.9)
    rim = subtract(circle(50, 50, 36.1), circle(50, 50, 33.1))
    point = shape('M45.5 45.5 Q36.8 37.8 30.2 38.4 Q31.9 34.7 28.3 28.3 '
                  'Q34.7 31.9 38.4 30.2 Q37.8 36.8 45.5 45.5Z')
    ray = shape('M50 18 L51.15 24.6 L50 45 L48.85 24.6Z')
    centre = subtract(circle(50, 50, 5.6), circle(50, 50, 3.35))
    return join(quarter_turns(join(corner, point, ray)), rule, rim, centre)


def almond():
    rim = 'M1 50 C19 11 81 11 99 50 C81 89 19 89 1 50Z'
    hatch = edge_hatching(100, 100, 3.86, 6, 1.24, 2.7)
    ground = join(hatch, hatch.transform(1, 0, 0, -1, 0, 100),
                  circle(50, 4.6, 4.15), circle(50, 95.4, 4.15))
    band = reflected(shape('M0 0H2L28 26H24L0 2Z M0 30L10.5 9.5L13 12L0 39Z'))
    band = join(band, band.transform(1, 0, 0, -1, 0, 100))
    ground = inside(ground, shape('M0 0H100L50 50Z M0 100H100L50 50Z'))
    end = shape('M0 0H1.63V30L6 40L1.63 50L6 60L1.63 70V100H0Z')
    ground = subtract(join(ground, band, reflected(end)), shape(rim))
    left = shape('M5.3 50 Q14.2 47.7 16 42 Q20.1 48.5 46.8 50 '
                 'Q20.1 51.5 16 58 Q14.2 52.3 5.3 50Z')
    up = shape('M50 24Q51.8 31.3 57 33Q50.8 36 50 47 '
               'Q49.2 36 43 33Q48.2 31.3 50 24Z')
    ray = shape('M27.2 33.6 L28.2 31.6 L44.9 44.6 L44 45.5Z')
    points = join(reflected(left), up, up.transform(1, 0, 0, -1, 0, 100),
                  circle(50, 50, 4.7), reflected(ray))
    return inside(join(ground, stroke(rim, 3.1), points,
                       reflected(ray).transform(1, 0, 0, -1, 0, 100)), square(100))


def wind_rose():
    # Horizontal hatching continues behind the eight lobes of the rose.
    ground = edge_hatching(100, 100, 3.84, 26, 1.22, 0.75)
    dark = shape('M44 1H56L50 22Z M14.8 19L18 14.5L27 27Z')
    ground = join(ground, quarter_turns(dark))
    petal = 'M50 18 C52.3 -13.6 7.2 7.1 27.4 27.4Z'
    mate = shape(petal).transform(0, 1, 1, 0, 0, 0)
    scallops = quarter_turns(join(shape(petal), mate))
    edge = stroke(petal, 1.8)
    edge = quarter_turns(join(edge, edge.transform(0, 1, 1, 0, 0, 0)))
    ground = subtract(ground, scallops)
    ground = join(ground, edge)
    rim = circle(50, 50, 34.6)
    ground = subtract(join(ground, rim), circle(50, 50, 30.8))
    jewel = circle(34.3, 11.8, 3.25)
    jewel = reflected(jewel)
    point = shape('M44.3 36.8 L50 17.5 L55.7 36.8 L50 44.3Z')
    glint = stroke('M36.8 44.7 L27.6 27.6 L44.7 36.8', 1.95)
    centre = subtract(circle(50, 50, 9.6), circle(50, 50, 4.25))
    return join(ground, quarter_turns(join(jewel, point, glint)), centre)


def crown():
    # The centre of the fan is at (75, 100). Two half wheels meet at a seam.
    field = edge_hatching(150, 100, 3.84, 26, 1.22, 0.75)
    rim = subtract(circle(0, 100, 30), circle(0, 100, 20.2))
    bars = shape('M0 2Q19 15 0 33Z M0 97L32 62L36 66L4 100H0Z M0 0H1.82V100H0Z')
    side = join(rim, bars, circle(33.9, 64.3, 6.5), circle(14.4, 53.5, 4.15),
                circle(42.4, 83.5, 4.08))
    left = inside(join(field, side, stroke('M0 0L75 100', 2.2)),
                  shape('M0 0L75 100H0Z'))
    ground = reflected(left, 150)
    fan = shape('M75 100 L24.6 32.8 Q75 -3.2 125.4 32.8Z')
    band = inside(subtract(circle(75, 100, 82.4), circle(75, 100, 78.7)), fan)
    cap = shape('M-8.5 -78.9 L-9.7 -93 C-9 -101.2 9 -101.2 9.7 -93 '
                'L8.5 -78.9Z')
    outer = pathops.Path()
    bead = circle(0, -90, 3.25)
    # Each lobe meets the two printed neighbours at the base.
    for angle in [-30, -18, -6, 6, 18, 30]:
        theta = math.radians(angle)
        co, si = math.cos(theta), math.sin(theta)
        matrix = (co, si, -si, co, 75, 100)
        lobe = cap.transform(*matrix)
        lobe.stroke(1.95, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4)
        lobe.convertConicsToQuads(.04)
        outer = join(outer, lobe, bead.transform(*matrix))
    end = circle(17.8, 7, 3.98)
    web = join(ground, band, outer, reflected(end, 150))
    # Open teeth, two solid points and a pierced band at the foot.
    tips = shape('M58 26 L69.4 45 L65.4 60 L58.8 52Z '
                 'M38 52L49 54L50.5 67 L42 66Z')
    rim = stroke('M50 67L44.1 33.3L65.4 60L75 25L84.6 60L105.9 33.3L100 67', 2.05)
    tips = join(tips, circle(54.6, 55.3, 2.64))
    head = join(reflected(tips, 150), rim, circle(75, 50.5, 3.25))
    base = inside(subtract(circle(75, 100, 42.1), circle(75, 100, 29.8)), fan)
    base = join(base, circle(75, 100, 23.5),
                stroke('M75 64V80 M55 71L64 83 M62 69L68 79 M95 71L86 83 M88 69L82 79', 1.65))
    base = inside(base, fan)
    base = subtract(base, join(circle(75, 64, 3.12),
                              reflected(circle(60, 67.3, 2.7), 150)))
    edge = stroke('M25.7 34.3L75 100L124.3 34.3', 2.1)
    return inside(join(web, head, base, edge), shape('M0 0H150V100H0Z'))


def pointed_arch():
    # Combination Border No. 12, character 5. One half of a 150-unit square.
    edge = stroke(
        'M12 133C0 130 2.4 104 2.4 85'
        'C2.4 55 17 31 45 31'
        'C69 31 81.5 49 81.5 68'
        'C81.5 106 28 107 28 71'
        'C28 55 47 50 48 66'
        'M28 70C28 51 41 43 55 34Q73 23 75 4'
        'M14 46Q31 25 19 21'
        'M11 75Q4 76 2.4 86'
        'M48 96C21 87 7 99 21 106'
        'M20 105Q18 93 30 93', 4.36)
    terminals = join(
        shape('M22 33Q23 27 11 26Q5 18 16 13C27 9 30 24 22 33Z'
              'M30 62C41 48 60 57 52 70Q45 76 41 70Q45 57 30 62Z'
              'M15 96Q16 104 25 104C33 114 6 119 15 96Z'),
        circle(10, 74.8, 7.25))
    openings = shape('M17 21Q18 17 22 22Z'
                     'M44 59Q49 59 49 64Z')
    face = subtract(join(edge, terminals), openings)
    lower = stroke(
        'M15 136Q36 154 65 140M56 130C59 112 75 111 75 128V139', 4.6)
    rule = shape('M0 127H57Q69 127 68 138H75V149L65 143L59 138.5H0Z')
    return inside(reflected(join(face, lower, rule), 150), square(150))


def outline(key):
    part = {'91': radial_tile, '22': crown, '22c': wind_rose,
            '23c': lozenge_corner, '23': almond, '12p': pointed_arch}[key]()
    # Suppress tiny triangular gaps where hatching meets a solid line.
    result = pathops.Path()
    for contour in part.contours:
        if contour.area >= 6.0:
            result.addPath(contour)
    return result


class CubicPen(SVGPathPen):
    def _qCurveToOne(self, pt1, pt2):
        start = self._getCurrentPoint()
        c1 = tuple((x + 2*y) / 3 for x, y in zip(start, pt1))
        c2 = tuple((x + 2*y) / 3 for x, y in zip(pt2, pt1))
        self._curveToOne(c1, c2, pt2)


def drawing(key):
    p = outline(key)
    height = 75 if key == '91' else 150 if key == '12p' else 100
    width = 150 if key == '22' else height
    scale = 1600/height
    # Binary fractions keep relative CFF moves exact at both seams.
    pen = CubicPen(None, ntos=lambda v: str(round(v*32)/32))
    p.draw(TransformPen(pen, (scale, 0, 0, -scale, 0, 1600)))
    return dict(path=pen.getCommands(), advance_width=round(width*scale),
                preserve_commands=True, preserve_coordinates=True)
