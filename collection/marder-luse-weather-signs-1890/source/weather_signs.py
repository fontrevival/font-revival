"""Weather signs on the measured grid of page 412, Chicago, 1890.

Coordinates grow rightwards and downwards. All hanging signs use a
common 348-unit body between the two end pieces. Their rails align
at y = 60, 68, 75 and 94. Each unit becomes four font units.
"""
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


# Centre lines of the lettering on the rods and the captions.
LETTERS = {
    'A': 'M4 28 L16 5 L28 28 M8 22 H22',
    'B': 'M5 28 V5 H16 C27 5 27 16 17 16 H5 M17 16 C28 16 28 28 17 28 H5',
    'C': 'M25 12 C21 1 5 2 5 16 C5 31 20 32 25 22',
    'D': 'M5 28 V5 H13 C28 5 28 28 13 28 Z',
    'E': 'M25 5 H5 V28 H25 M5 16 H21',
    'F': 'M25 5 H5 V28 M5 16 H21',
    'H': 'M5 5 V28 M5 16 H25 M25 5 V28',
    'I': 'M5 5 V28',
    'K': 'M5 5 V28 M5 18 L24 5 M13 13 L25 28',
    'L': 'M5 5 V28 H25',
    'M': 'M5 28 V5 L18 24 L31 5 V28',
    'N': 'M5 28 V5 L25 28 V5',
    'O': 'M16 5 C31 5 31 28 16 28 C1 28 1 5 16 5 Z',
    'P': 'M5 28 V5 H16 C28 5 28 18 16 18 H5',
    'R': 'M5 28 V5 H16 C28 5 28 17 16 17 H5 M16 17 Q24 17 25 28',
    'S': 'M24 10 C20 1 4 4 5 11 C5 18 25 15 25 22 C25 29 9 32 5 23',
    'T': 'M5 5 H27 M16 5 V28',
    'U': 'M5 5 V19 C5 32 25 32 25 19 V5',
    'V': 'M5 5 L15 28 L25 5',
    'W': 'M5 5 L12 28 L20 11 L28 28 L35 5',
    "'": 'M5 12 L6 5',
}


def caption(word, boxes):
    result = []
    for letter, (x, w) in zip(word.replace(' ', ''), boxes, strict=True):
        y, h = (5, 33) if w > 0 else (354, 33)
        w = abs(w)
        if letter.islower():
            y, h = 360, 27
        if letter == "'":
            h = 16
        p = stroke(LETTERS[letter.upper()], 7.45 if letter.upper() in 'ABPRSW' else 8.05)
        l, t, r, b = p.bounds
        sx, sy = w / (r - l), h / (b - t)
        result.append(p.transform(sx, 0, 0, sy, x - sx*l, y - sy*t))
    return union(*result)


BLUE = [(99, 30), (143, 27), (184, 30), (230, 27)]
TEXT = {
    'red': ('RED', [(63, 30), (97, 26), (128, 31)]),
    'fair': ('WHITE CLEAR or FAIR', [
        (80, 39), (131, 30), (176, 9), (199, 30), (241, 26),
        (4, -31), (39, -25), (68, -26), (98, -31), (133, -30),
        (172, -25), (201, -23), (238, -25), (266, -28), (298, -9), (312, -30)]),
    'cold': ("BL'K CENTER COLD WAVE", [
        (16, 29), (49, 23), (76, 10), (94, 31), (142, 32), (178, 27),
        (210, 29), (243, 30), (275, 27), (307, 31),
        (35, -31), (69, -32), (105, -26), (135, -30), (181, -39), (223, -30),
        (256, -27), (286, -29)]),
    'rain': ('BLUE RAIN', BLUE + [(103, -31), (144, -32), (188, -11), (214, -31)]),
    'temperature': ("BLACK TEMP'R'TURE", [
        (73, 30), (116, 26), (152, 31), (194, 31), (238, 31),
        (8, -29), (40, -27), (71, -36), (111, -27), (141, -8), (153, -28),
        (186, -8), (203, -30), (236, -29), (269, -30), (305, -28)]),
    'winter': ('BLUE RAIN or SNOW', BLUE + [
        (16, -30), (49, -30), (82, -10), (95, -29), (139, -26), (168, -23),
        (203, -28), (235, -29), (268, -31), (302, -40)]),
}

def rail(width, loops):
    rod = shape(f'M0 60 H{width} V68 H0 Z M0 75 H{width} V94 H0 Z')
    for x in loops:
        loop = shape('M-8 97 V62 C-7 52 6 52 8 62 V97 Z').transform(1, 0, 0, 1, x, 0)
        glint = stroke('M-2 61 Q-4 76 -1 87', 3.7).transform(1, 0, 0, 1, x, 0)
        rod = remove(union(rod, loop), glint)
    return rod


def end():
    knob = shape('M22 56 C31 36 60 42 60 76 C60 109 31 117 22 94 Z')
    return remove(union(rail(32, []), knob),
                  shape('M29 65 C29 44 52 49 42 61 Q37 74 39 80 Q36 95 33 81 Z'))


def hanging(key):
    if key == 'finial':
        return end()
    if key == 'red':
        base = union(end().transform(-1, 0, 0, 1, 60, 0),
                     rail(150, [38, 131]).transform(1, 0, 0, 1, 32, 0),
                     shape('M60 93 H162 L114 330 Q111 338 109 330 Z'))
        details = ['M74 96 Q113 99 150 96 Q112 117 74 96 Z']
        for x, bottom in [(77, 147), (86, 186), (96, 216), (104, 258), (111, 299),
                          (120, 254), (130, 224), (140, 182), (149, 142)]:
            details.append(f'M{x-2} 117 L{x+2} 126 L{x} {bottom} Z')
        return remove(base, shape(' '.join(details)))
    staff = rail(348, [53, 295])
    if key == 'temperature':
        return union(staff, shape('M53 92 H295 L178 332 Q174 340 170 332 Z '
                                  'M72 94 Q174 118 276 94 Z'))
    if key in ['rain', 'winter']:
        field = shape('M52 92 H296 V335 H52 Z')
        return remove(union(staff, field), shape(
            'M73 94 Q174 118 275 94 Z M97 111 Q172 131 246 111 Q172 138 97 111 Z '
            'M124 128 Q170 140 223 126 Q178 146 124 128 Z '
            'M150 142 Q167 147 195 142 Q167 153 150 142 Z'))
    cloth = shape('M52 91 H296 V335 H52 Z M60 101 V327 H288 V101 Q174 127 60 101 Z '
                  'M76 94 Q174 111 272 94 Z')
    if key == 'fair':
        folds = ('M60 102 Q67 133 75 153 Q74 125 60 102 Z '
                 'M61 102 Q83 140 122 156 Q94 130 61 102 Z '
                 'M65 103 Q125 137 171 143 Q132 126 65 103 Z '
                 'M287 103 Q226 137 172 155 Q233 144 287 103 Z '
                 'M285 104 L229 159 Q260 141 285 104 Z '
                 'M288 104 Q276 143 262 157 Q269 129 288 104 Z')
    else:
        folds = ('M60 102 Q83 138 131 161 Q95 126 60 102 Z '
                 'M66 104 Q108 141 148 150 Q111 123 66 104 Z '
                 'M121 127 Q147 134 165 135 Q145 145 121 127 Z '
                 'M133 141 L154 150 Q217 134 286 102 Q222 143 154 155 Z '
                 'M288 103 Q275 142 232 161 Q263 136 288 103 Z '
                 'M123 164 H225 V266 H123 Z')
    return union(staff, cloth, shape(folds))


def upright():
    field = shape('M10 15 C-3 11 -3 1 10 1 H26 C37 1 37 11 24 15 V22 H286 V292 H24 V335 H10 Z')
    return remove(field, stroke(
        'M44 190 V109 H61 C90 109 90 148 61 148 H44 M61 148 C94 148 94 190 61 190 H44 '
        'M106 109 V190 H137 M150 109 V171 C150 198 186 198 186 171 V109 '
        'M242 109 H207 V190 H244 M207 148 H228 M260 190 V189', 6.4))


def outline(key):
    if key == 'blue':
        return upright()
    flag = hanging(key)
    if key in TEXT:
        flag = union(flag, caption(*TEXT[key]))
    return flag


def drawing(key):
    p = outline(key)
    pen = SVGPathPen(None, ntos=lambda v: str(round(v, 3)))
    width = {'blue': 286, 'red': 182, 'finial': 60}.get(key, 348)
    left = 65 if key == 'blue' else 0
    p.draw(TransformPen(pen, (4, 0, 0, -4, left, 1600)))
    return dict(path=pen.getCommands(), advance_width=4*width + 2*left,
                preserve_commands=True, preserve_coordinates=True)
