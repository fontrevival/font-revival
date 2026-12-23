"""Lindsay Nonpareil Border No. 2, from the loose sorts and two composed frames.

Coordinates are tenths of a rotated Lindsay scan pixel from the centre.
The repeat interval is 29 pixels. Paths follow the registration averages.
"""
import pathops
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path


def outline(command, width=None):
    path = pathops.Path()
    parse_path(command, path.getPen())
    if width:
        path.stroke(width, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 3)
        path.convertConicsToQuads(.04)
    return path


def unit(corner):
    # Four dark, pointed petals and the pale spot between them.
    petal = outline('M0 -109 C8 -99 27 -89 27 -72 Q27 -55 0 -39 '
                    'Q-27 -55 -27 -72 C-27 -89 -8 -99 0 -109 Z')
    pieces = [petal.transform(a, b, -b, a, 0, 0)
              for a, b in ((1, 0), (0, 1), (-1, 0), (0, -1))]
    pieces.append(outline('M0 -11 Q19 0 0 11 Q-19 0 0 -11 Z'))

    if corner:
        # The outer rails turn a quarter circle at the small ring.
        pieces += [
            outline('M-42 33 Q-85 84 -117 127 C-145 83 -146 -57 -115 -92 '
                    'M-92 -115 C-57 -146 83 -145 127 -117 Q85 -84 33 -42', 9),
            outline('M-111 -112 C-96 -130 -80 -109 -95 -94 '
                    'C-111 -80 -130 -96 -111 -112 Z', 9),
            outline('M-92 -92 L-53 -54 M44 44 L99 99', 9),
            outline('M71 71 Q115 72 112 112 Q72 115 71 71 Z'),
        ]
        # Short strokes on either side of the central dot.
        pieces += [outline('M-50 -51 L-33 -34 M31 32 L56 57', 8),
                   outline('M35 49 Q35 36 50 35 Q62 39 60 52 Q55 66 35 49 Z')]
    else:
        # The two arches face each other across the petals.
        top = outline('M-39 -40 C-56 -64 -102 -82 -130 -112 '
                      'C-69 -145 69 -145 130 -112 '
                      'C102 -82 56 -64 39 -40', 9)
        pieces.extend([top, top.transform(-1, 0, 0, -1, 0, 0)])
        tip = outline('M107 -110 C107 -127 132 -126 133 -112 C133 -95 107 -95 107 -110 Z')
        for x, y in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
            cap = tip.transform(x, 0, 0, y, 0, 0)
            if x != y:
                cap.reverse()
            pieces.append(cap)
    art = pathops.Path()
    pathops.union(pieces, art.getPen())
    return art


def drawing(corner):
    scale = 1800 / 290
    pen = SVGPathPen(None)
    unit(corner).draw(TransformPen(pen, (scale, 0, 0, -scale, 900, 900)))
    return dict(path=pen.getCommands(), advance_width=1800)
