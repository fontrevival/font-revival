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


# The numbered positions are on printed pages 405, 408 and 409.
SMALL = {
    'crescent': (
        'M21 4 C24 3 26 6 23 9 C12 21 23 41 38 36 '
        'C42 34 44 38 40 41 C25 56 3 46 4 26 Q4 10 21 4Z'),
    'sprig': (
        'M14 45 Q19 43 19 40 C14 39 4 37 4 31 Q4 28 8 26 '
        'C9 -2 31 -2 32 26 Q37 30 36 33 C35 37 29 38 26 40 '
        'Q23 46 16 49 Q12 50 12 48 Q12 47 14 46Z'),
    'clover': (
        'M23 10 C9 -5 -5 11 10 23 C-4 35 8 47 21 41 '
        'Q18 45 11 47 C7 49 9 55 15 52 Q22 48 26 40 '
        'C42 47 50 31 36 23 C50 10 39 -5 23 10Z'),
}


def brace(key):
    # The dashes have flat ends. Measured width of the rule is 8.
    if key == 'extend':
        return shape('M0 -4 H50 V4 H0Z')
    if key == 'crown':
        return shape(
            'M0 -4 H35 L46.6 -21.5 Q50 -27 53.4 -21.5 L65 -4 H100 '
            'V4 H63 Q61 4 59.6 2 L50 -12.3 L40.4 2 Q39 4 37 4 H0Z')
    tip = shape(
        'M100 -4 H16 Q13.6 -4 12.5 -1.9 L.6 19.1 C-1.8 24 4.8 27.5 7.5 23.1 '
        'L18.3 4 H100Z')
    # Keep two font units clear at the round cap for quadratic conversion.
    x = tip.bounds[0]
    ratio = 99.75/(100-x)
    tip = tip.transform(ratio, 0, 0, 1, .25-x*ratio, 0)
    return tip if key == 'start' else tip.transform(-1, 0, 0, 1, 100, 0)


# Dark outlines. The five hollows in each toe row and the long white
# channel in each arch come from the large pair of prints, Nos. 5 and 6.
LEFT = (
    'M43 21 C42 9 48 5 55 4 C65 3 69 12 70 24 '
    'C71 41 78 48 80 63 C84 82 81 90 81 111 '
    'C81 143 86 175 80 187 C76 196 69 201 59 201 '
    'C35 201 31 170 28 151 C25 124 11 96 6 79 '
    'C2 65 6 56 14 58 C9 46 16 40 22 43 '
    'C20 32 24 28 33 30 Q31 19 43 21Z')
LEFT_TOES = [
    'M10 74 C7 58 17 59 17 70 Q16 76 15 80 Q14 85 11 82Z',
    'M17 54 C15 42 23 45 26 53 L25 68 C19 65 20 58 17 54Z',
    'M27 43 Q24 28 33 34 L38 39 C40 47 38 52 35 56 Q28 52 27 43Z',
    'M37 33 Q37 19 46 28 Q51 32 49 43 L47 47 C39 45 39 39 37 33Z',
    'M48 16 Q52 5 60 11 C67 15 64 22 59 26 Q54 31 51 24Z',
]
RIGHT = (
    'M41 19 C45 15 54 18 52 27 Q63 24 62 39 Q75 36 72 52 '
    'C84 50 85 65 80 84 C72 110 68 120 63 156 '
    'C60 181 49 201 32 201 C10 202 3 179 5 147 '
    'C7 117 6 93 6 77 C7 65 12 57 14 40 '
    'C17 13 24 2 34 4 Q44 4 41 19Z')
RIGHT_TOES = [
    'M23 23 C25 17 28 7 34 8 Q40 10 35 20 C32 27 26 28 23 23Z',
    'M38 35 C40 24 46 20 47 26 Q48 36 41 38 Q38 38 38 35Z',
    'M49 40 Q53 29 57 33 Q60 38 53 45 Q47 48 49 40Z',
    'M60 52 Q64 40 68 43 Q71 51 64 56 Q58 57 60 52Z',
    'M69 65 Q70 57 74 58 Q80 61 77 68 Q70 71 69 65Z',
]


def interpolated(a, b, count):
    for i in range(count):
        t = i/(count-1)
        u, v, x, y, m, n = [z+t*(w-z) for z, w in zip(a, b)]
        yield f'M{u} {v} Q{x} {y} {m} {n}'


def hatch(left):
    if left:
        fans = [
            ((14, 77, 27, 90, 41, 103), (22, 124, 37, 141, 50, 147), 10, 1.9),
            ((26, 133, 40, 147, 51, 151), (32, 167, 45, 176, 57, 176), 7, 1.94),
            ((32, 172, 50, 188, 81, 175), (44, 194, 66, 201, 79, 193), 5, 2.15),
            ((17, 72, 31, 84, 39, 97), (37, 51, 41, 66, 43, 81), 6, 1.86),
            ((41, 48, 44, 67, 46, 79), (67, 36, 67, 65, 52, 85), 7, 1.94),
            ((72, 42, 68, 71, 53, 91), (80, 91, 73, 118, 60, 132), 9, 1.82),
            ((79, 105, 73, 128, 61, 136), (79, 147, 74, 156, 62, 160), 6, 1.78),
            ((81, 153, 74, 163, 62, 165), (82, 169, 75, 173, 58, 175), 4, 1.92),
            ((64, 40, 67, 49, 70, 61), (74, 61, 68, 89, 67, 113), 4, 1.09),
            ((21, 91, 22, 115, 32, 141), (29, 121, 37, 148, 53, 169), 4, 1.04),
            ((56, 196, 53, 177, 49, 168), (76, 190, 69, 174, 68, 155), 5, 1.21),
        ]
        toes = ['M11 82 L11 75 M14 83 L15 76', 'M22 68 L21 60 M26 66 L24 57',
                'M29 55 L30 49 M33 55 L35 45 M37 55 L38 49',
                'M40 46 L41 38 M44 47 L45 36 M47 46 L48 39',
                'M53 39 L50 21 M57 36 L55 23 M61 36 L59 24 M65 32 L62 20']
    else:
        fans = [
            ((12, 53, 21, 71, 26, 76), (36, 45, 39, 62, 38, 74), 7, 2.04),
            ((41, 45, 42, 64, 41, 73), (66, 63, 59, 74, 48, 79), 7, 2.06),
            ((11, 73, 24, 71, 34, 78), (9, 78, 24, 79, 34, 83), 2, 2.0),
            ((9, 82, 21, 82, 32, 87), (9, 129, 19, 133, 29, 128), 12, 1.85),
            ((11, 60, 20, 75, 31, 88), (10, 130, 15, 139, 21, 148), 14, 1.43),
            ((8, 135, 20, 135, 28, 132), (8, 176, 19, 170, 28, 163), 9, 1.95),
            ((67, 67, 59, 77, 49, 82), (76, 85, 57, 81, 50, 87), 4, 1.88),
            ((74, 90, 60, 90, 49, 91), (61, 147, 49, 145, 40, 144), 15, 2.03),
            ((60, 154, 50, 149, 40, 148), (53, 169, 46, 162, 38, 151), 5, 1.85),
            ((42, 169, 43, 166, 42, 162), (38, 157, 42, 166, 46, 172), 2, 1.9),
            ((10, 182, 23, 171, 27, 167), (21, 194, 25, 181, 29, 177), 5, 1.9),
            ((27, 171, 43, 173, 56, 164), (22, 194, 33, 199, 48, 193), 7, 1.96),
            ((21, 194, 23, 187, 27, 183), (49, 192, 39, 184, 38, 180), 7, 1.68),
            ((12, 49, 20, 57, 38, 62), (9, 57, 20, 66, 26, 66), 3, 1.42),
            ((61, 127, 49, 104, 49, 98), (68, 103, 63, 94, 61, 79), 5, 1.24),
            ((59, 159, 49, 143, 49, 128), (56, 127, 49, 117, 45, 114), 4, 1.39),
        ]
        toes = ['M21 21 L33 24 M21 25 L34 28 M20 34 L30 35 M22 38 L29 38',
                'M37 36 L40 42 M41 35 L44 42', 'M48 42 L47 47 M53 44 L53 48',
                'M59 53 L58 58 M63 54 L62 59', 'M71 68 L74 73 M75 68 L77 72']
    strokes = [stroke(s, w) for a, b, n, w in fans for s in interpolated(a, b, n)]
    return union(*strokes, *[stroke(s, 1.7) for s in toes])


def footprint(left):
    if left:
        field = ('M11 88 C22 70 46 53 66 44 C83 70 72 96 78 136 '
                 'C81 180 80 196 59 197 C39 196 35 176 31 151 Q26 126 11 82Z')
        arch = ('M40 88 Q43 78 50 81 C51 103 62 131 60 164 '
                'Q59 176 54 166 C49 149 46 118 41 99Z')
        body, toes = LEFT, LEFT_TOES
    else:
        field = ('M18 46 C35 49 53 56 74 83 C57 127 64 193 33 197 '
                 'C6 197 9 155 11 125 Q8 65 18 42Z')
        arch = ('M39 75 C44 72 50 85 48 96 C46 117 38 146 37 164 '
                'Q31 176 29 164 C29 133 32 90 39 75Z')
        body, toes = RIGHT, RIGHT_TOES
    channels = remove(union(shape(field), *[shape(t) for t in toes]), hatch(left))
    joined = remove(shape(body), channels, shape(arch))
    clean = pathops.Path()
    for contour in joined.contours:
        if contour.area >= 1.2:
            clean.addPath(contour)
    return clean


def outline(key):
    if key in SMALL:
        return shape(SMALL[key])
    if key in ('left', 'right'):
        return footprint(key == 'left')
    return brace(key)


def drawing(key):
    p = outline(key)
    pen = SVGPathPen(None, ntos=lambda v: str(round(v, 3)))
    a, b, x, y = p.bounds
    if key in ('start', 'crown', 'end', 'extend'):
        scale, width, dx, dy = 8, 400 if key == 'extend' else 800, 0, 800
    else:
        scale = 8 if key in ('left', 'right') else 23
        width = round((x-a)*scale)+120
        dx = width/2-scale*(a+x)/2
        dy = 800+scale*(b+y)/2
    p.draw(TransformPen(pen, (scale, 0, 0, -scale, dx, dy)))
    return dict(path=pen.getCommands(), advance_width=width,
                preserve_commands=True, preserve_coordinates=True)
