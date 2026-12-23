"""Pica borders 1 and 2. Draw loose units at the measured pitch of the frame.

All coordinates increase down the scan. The first corner uses a 435-unit
reading square. Loop details use the 768-unit registration median. The
four-petal units use a 260-unit square centred on the cross.
"""
from math import cos, sin, pi

import pathops
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen


def combine(paths):
    result = pathops.Path()
    for path in paths:
        result = pathops.op(result, path, pathops.PathOp.UNION)
    return result


def rotate(piece, angle):
    c, s = cos(angle), sin(angle)
    return piece.transform(c, s, -s, c, 0, 0)


def first_corner(draw):
    # One rolled corner, copied by quarter turns about the ring.
    curl = draw('M-76 -172 L76 -172 C82 -144 108 -120 121 -117 '
                'C139 -114 165 -102 172 -76 '
                'M75 -172 C77 -209 133 -200 116 -177 C108 -167 94 -182 109 -186 '
                'M171 -76 C206 -75 206 -128 178 -117 C165 -112 172 -96 180 -104', 9)
    diagonal = draw('M118 -120 Q146 -145 159 -171 '
                    'C184 -215 223 -166 174 -154 Q151 -149 118 -120 Z', 13)
    edge = draw('M-57 -137 H57 Q79 -84 137 -57', 26)
    strokes = [draw('M-27 0 C-27 -35 27 -35 27 0 C27 35 -27 35 -27 0 Z', 18)]
    for i in range(4):
        strokes += [rotate(p, i * pi / 2) for p in (curl, diagonal, edge)]
    tick = draw('M0 -84 L0 -69', 10)
    strokes += [rotate(tick, (i + .5) * pi / 8) for i in range(16)]
    return combine(strokes)


def scroll(draw):
    # Two interlocking turns. The engraved shade on each turn has seven bars.
    pieces = []
    for start in (0, 366):
        band = [
            draw('M44 183 C44 92 90 38 177 38 Q318 28 369 154', 14),
            draw('M48 179 C58 80 112 34 178 40 C116 58 107 115 116 181 Z'),
            draw('M47 183 L257 183', 12),
            draw('M165 40 C222 40 233 80 251 150 L373 571', 20),
            draw('M44 225 L166 647 Q181 708 234 708', 14),
            draw('M66 594 C67 653 132 711 228 709 Q353 710 372 571', 13),
            draw('M369 565 C352 664 313 704 225 709 C293 692 297 624 285 564 Z'),
            draw('M136 533 L353 545', 11),
            draw('M212 39 Q328 49 354 195 Q315 81 212 39 Z'),
            draw('M83 561 C92 635 135 674 199 698 Q115 641 83 561 Z'),
        ]
        for x, y in [(263, 212), (277, 258), (289, 305), (302, 352),
                     (316, 399), (330, 445), (343, 492)]:
            band.append(draw(f'M{x} {y} q-42 -21 -118 5 q85 20 118 -5 Z'))
            band.append(draw(f'M{x - 78} {y + 5} L{x - 208} {y + 13}', 7))
        pieces.extend(p.transform(1, 0, 0, 1, start, 0) for p in band)
    pieces.extend([draw('M361 141 Q396 173 409 195 L518 642', 12),
                   draw('M373 575 C393 651 451 693 537 705', 12)])
    return combine(pieces)


def flower(draw, corner):
    petal = draw('M0 -71 Q8 -58 22 -46 Q6 -32 0 -20 Q-6 -32 -22 -46 Q-8 -58 0 -71 Z')
    paths = [rotate(petal, i * pi / 2) for i in range(4)]
    paths.extend([draw('M0 -38 V38 M-33 0 H33', 5),
                  draw('M0 -10 Q17 0 0 10 Q-17 0 0 -10 Z')])
    if corner:
        loop = draw('M-65 -65 C-81 -67 -114 -57 -114 -91 '
                    'C-114 -127 -67 -121 -66 -93 Z', 7)
        paths.extend([loop, rotate(loop, pi),
                      draw('M-64 -64 Q17 -124 108 -81 Q42 -42 7 -6 '
                           'M-64 -64 Q-124 17 -81 108 Q-42 42 -6 7 '
                           'M-66 -66 L8 9 Q47 35 77 66 '
                           'M10 11 Q37 55 66 77', 6)])
    else:
        rail = draw('M-7 -6 Q-59 -41 -107 -68 Q0 -111 107 -68 '
                    'Q59 -41 7 -6', 6)
        paths.extend([rail, rotate(rail, pi)])
    return combine(paths)


def drawing(unit, draw, bounds, advance):
    shape = {'pica-1-corner': lambda: first_corner(draw),
             'pica-1-repeat': lambda: scroll(draw),
             'pica-2-corner': lambda: flower(draw, True),
             'pica-2-repeat': lambda: flower(draw, False)}[unit]()
    x, y, right, bottom = shape.bounds
    left, low, high_x, high_y = bounds
    sx, sy = (high_x - left) / (right - x), (high_y - low) / (bottom - y)
    pen = SVGPathPen(None)
    shape.draw(TransformPen(pen, (sx, 0, 0, -sy, left - sx*x, high_y + sy*y)))
    return dict(path=pen.getCommands(), advance_width=advance)
