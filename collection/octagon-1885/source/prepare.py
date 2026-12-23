"""William F. Capitain’s Octagon after the 1885 drawing and the 1887–90 settings.

Centre lines are measured downwards in hundredths of the capital.
"""
import argparse
import json
from pathlib import Path

import pathops
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path


# Advances of the first digital edition, in font units.
ADVANCES = {
    'A': 1005, 'B': 1001, 'C': 970, 'D': 1020, 'E': 1047, 'F': 832,
    'G': 977, 'H': 1087, 'I': 337, 'J': 545, 'K': 1041, 'L': 1019,
    'M': 1131, 'N': 1063, 'O': 964, 'P': 892, 'Q': 1026, 'R': 986,
    'S': 971, 'T': 880, 'U': 1063, 'V': 1064, 'W': 1339, 'X': 960,
    'Y': 846, 'Z': 1069, 'Æ': 1533, 'Œ': 1639, '&': 1098, '$': 997,
    '1': 739, '2': 994, '3': 970, '4': 973, '5': 982, '6': 983,
    '7': 862, '8': 1007, '9': 965, '0': 984, 'a': 835, 'b': 822,
    'c': 757, 'd': 787, 'e': 688, 'f': 413, 'g': 790, 'h': 908,
    'i': 320, 'j': 334, 'k': 868, 'l': 335, 'm': 1353, 'n': 829,
    'o': 746, 'p': 790, 'q': 819, 'r': 535, 's': 753, 't': 578,
    'u': 816, 'v': 760, 'w': 1131, 'x': 695, 'y': 831, 'z': 794,
    'æ': 1230, 'œ': 1306, '.': 277, ',': 239, ';': 370, ':': 401,
    '-': 406, '!': 358, '?': 760, '’': 249, ' ': 270,
}


def lines():
    yield 'A', 'M24 100 L0 0 H45 L137 100 M14 59 H99'
    yield 'B', 'M0 0 H96 L114 13 L119 32 L107 46 L127 59 L135 85 L124 100 H32 Z M14.72 46 H108'
    yield 'C', 'M119 35 L115 22 L87 0 H16 L0 21 L19 80 L47 100 H118 L132 80 L126 61'
    yield 'D', 'M0 0 H102 L126 20 L146 81 L132 100 H32 Z'
    yield 'E', 'M108 0 H0 L32 100 H140 M14.4 45 H90'
    yield 'F', 'M110 0 H0 L32 100 M14.4 45 H90'
    yield 'G', 'M119 33 L115 21 L87 0 H16 L0 21 L19 80 L47 100 H118 L132 80 L123 52 H64'
    yield 'H', 'M0 0 L32 100 M110 0 L142 100 M14.72 46 H124.72'
    yield 'I', 'M0 0 L32 100'
    yield 'J', 'M41 0 L67 81 L54 100 H22 L4 86 L0 72'
    yield 'K', 'M0 0 L32 100 M21.76 68 L106 0 M48 47 L139 100'
    yield 'L', 'M0 0 L32 100 H138'
    yield 'M', 'M32 100 L0 0 H4 L116 100 H76 L132 0 H136 L168 100'
    yield 'N', 'M32 100 L0 0 L145 100 L113 0'
    yield 'O', 'M16 0 H87 L115 21 L134 80 L118 100 H47 L19 80 L0 21 Z'
    yield 'P', 'M32 100 L0 0 H100 L116 13 L123 35 L111 48 H15.36'
    yield 'Q', 'M16 0 H87 L115 21 L134 80 L118 100 H47 L19 80 L0 21 Z M73 72 L88 119.76 H141'
    yield 'R', 'M32 100 L0 0 H100 L116 13 L123 35 L111 48 H15.36 M79 48 L136 100'
    yield 'S', ('M112 23 L109 13 L92 0 H12 L0 14 L6 33 L25 47 H109 '
                'L129 61 L137 85 L125 100 H45 L23 84 L19 72')
    yield 'T', 'M0 0 H117 M58.5 0 L90.5 100'
    yield 'U', 'M0 0 L26 81 L51 100 H122 L136 81 L110 0'
    yield 'V', 'M0 0 L98 100 H146 L114 0'
    yield 'W', 'M0 0 L91 100 H127 L104 0 H76 L167 100 H195 L172 0'
    yield 'X', 'M0 0 L146 100 M77 0 L47 100'
    yield 'Y', 'M0 0 L86 55 L100.4 100 M86 55 L116 0'
    yield 'Z', 'M0 0 H112 L40 100 H146'
    yield 'Æ', 'M0 100 L28 0 H180 M73 0 L105 100 H218 M12.32 56 H90.92 M87.4 45 H166'
    yield 'Œ', 'M206 0 H16 L0 21 L19 80 L47 100 H238 M90 0 L122 100 M104.4 45 H185'
    yield '&', 'M142 100 H127 L0 0 H50 L47 100 H91 L112 45 H137'
    yield '$', ('M117 27 L113 15 L92 0 H14 L0 15 L7 34 L25 48 H114 '
                'L131 63 L138 86 L127 100 H45 L23 84 L19 72 M54 -6.23 L92.77 114.89')
    yield '1', 'M0 31 L33 6 M31 0 L63 100 M23 100 H106'
    yield '2', 'M6 38 L0 20 L15 0 H96 L118 17 L124 36 L32 100 H140'
    yield '3', ('M3 25 L0 15 L11 0 H91 L109 12 L116 34 L106 46 L126 58 L135 85 '
                'L124 100 H43 L23 85 L19 72 M106 46 H46')
    yield '4', 'M139 64 H0 L16 0 H71 L103 100 M67 100 H139'
    yield '5', 'M100 0 H0 L14 44 H105 L123 58 L132 84 L122 100 H42 L22 85 L18 71'
    yield '6', ('M116 24 L112 13 L94 0 H12 L0 16 L22 85 L42 100 H123 L135 86 L127 61 '
                'L106 43 H29 L15 63')
    yield '7', 'M7 25 L0 0 H109 L77 100 M37 100 H118'
    yield '8', ('M14 0 H94 L113 14 L120 33 L108 46 H24 L6 33 L0 14 Z '
                'M24 46 L13 60 L21 85 L42 100 H123 L135 85 L127 60 L108 46')
    yield '9', ('M18 71 L22 84 L42 100 H122 L135 85 L113 16 L93 0 H11 L0 15 L8 41 '
                'L29 56 H107 L120.65 40')
    yield '0', 'M16 0 H87 L115 21 L134 80 L118 100 H47 L19 80 L0 21 Z'
    yield 'a', ('M3 57 L0 48 L11 33 H62 L79 46 L96 100 H110 '
                'M84.7 64 H19 L11 75 L15 88 L33 100 H75 L90 81')
    yield 'b', 'M0 0 L32 100 M16 50 L27 35.87 H75 L95 49 L108 88 L99 100 H48 L27 84'
    yield 'c', 'M76 51 L74 46 L55 33 H10 L0 46 L13 86 L33 100 H80 L89 87 L86 76'
    yield 'd', 'M65 0 L97 100 M81 50 L60 35.87 H11 L0 50 L13 87 L32 100 H78 L92 84'
    yield 'e', 'M7 59 H83 L79 47 L59 33 H10 L0 46 L13 87 L32 100 H85 L92 88 L89 79'
    yield 'f', 'M47 0 H22 L14 10 L42.8 100 M0 35.87 H49'
    yield 'g', ('M10 33 H51 L69 46 L75 66 L66 77 H24 L6 66 L0 46 Z M69 46 L81 33 '
                'M40 63 L11 92 H82 L91 98 L93 105 L86 112 H11')
    yield 'h', 'M0 0 L32 100 M16 50 L27 35.87 H77 L94 49 L111 100'
    yield 'i', 'M0 0 L2.1 6.6 M10.56 33 L32 100'
    yield 'j', 'M4 0 L6.1 6.6 M14.56 33 L37 103 L27 115 H0'
    yield 'k', 'M0 0 L32 100 M26.88 84 L90 33 M52 63.7 L112 100'
    yield 'l', 'M0 0 L32 100'
    yield 'm', ('M0 33 L21.44 100 M4.48 47 L15 33 H64 L81 46 L98.28 100 '
                'M81 46 L91 33 H140 L159 46 L176.28 100')
    yield 'n', 'M0 33 L21.44 100 M4.48 47 L15 33 H64 L82 46 L99.28 100'
    yield 'o', 'M10 33 H58 L77 47 L90 87 L80 100 H32 L13 87 L0 46 Z'
    yield 'p', 'M0 33 L26.1648 114.76 M4.48 47 L15 33 H64 L82 46 L95 87 L85 100 H39 L17 85'
    yield 'q', 'M75 33 L101.3632 115.385 M79 46 L61 33 H11 L0 46 L13 87 L32 100 H81 L91.32 84'
    yield 'r', 'M0 33 L21.44 100 M4.48 47 L15 33 H43 L60 45 L63 54'
    yield 's', 'M76 49 L74 44 L58 33 H9 L0 44 L4 55 L20 66 H73 L86 76 L90 89 L82 100 H29 L15 89 L12 80'
    yield 't', 'M11 0 L38.2 85 L58 100 H78 M0 35.87 H61'
    yield 'u', 'M0 33 L17 87 L36 100 H83 L94 86 M77 33 L98.44 100'
    yield 'v', 'M0 33 L70 100 H99 L77.56 33'
    yield 'w', 'M0 33 L64 100 H91 L76 33 H55 L119 100 H147 L132 33'
    yield 'x', 'M0 33 L91 100 M50 33 L31 100'
    yield 'y', 'M0 33 L16 84 L33 95.5 H82 L92 82 M76 33 L99 105 L90 116 H18'
    yield 'z', 'M0 33 H78 L26 100 H105'
    yield 'æ', ('M3 57 L0 48 L11 33 H62 L79 46 L91.8 86 M84.7 64 H19 L11 75 '
                'L15 88 L33 100 H80 L91.8 86 M79 46 L89 33 H138 L158 47 L163 63 H84 '
                'M91.8 86 L111 100 H163 L172 87 L169 78')
    yield 'œ', ('M10 33 H58 L77 47 L90 87 L80 100 H32 L13 87 L0 46 Z '
                'M77 47 L88 33 H138 L157 47 L162 62 H82 M90 87 L110 100 H163 L172 87 L169 78')
    yield '.', 'M0 100 H19'
    yield ',', 'M0 100 H20 L14 118'
    yield ';', 'M0 39 H21 M19 100 H40 L35 118'
    yield ':', 'M0 39 H21 M19 100 H40'
    yield '-', 'M0 65 H38'
    yield '!', 'M0 5 L24.32 81 M20 100 H41'
    yield '?', 'M6 26 L0 15 L12 0 H66 L89 18 L95 37 L41 65 L46 80 M43 100 H63'
    yield '’', 'M0 0 H20 L14 18'


def outline(path, sx=1, sy=1, weight=5.18):
    pen = pathops.Path()
    parse_path(path, pen.getPen())
    pen = pen.transform(sx, 0, .32 * (sy - sx), sy, 0, 0)
    _, low, _, high = pen.bounds
    # Extend open end strokes that meet a line. Trim them at that line
    # after stroking. A horizontal arm already has its full depth.
    extended = pathops.Path()
    for stroke in pen.contours:
        pts = list(stroke.points)
        closed = list(stroke.segments)[-1][0] == 'closePath'
        if not closed and len(pts) >= 2:
            for i, j in ((0, 1), (-1, -2)):
                x, y = pts[i]
                u, v = pts[j]
                if y in (low, high) and y != v:
                    t = weight * 2 / abs(y-v)
                    pts[i] = x + (x-u)*t, y + (y-v)*t
        extended.moveTo(*pts[0])
        for pt in pts[1:]:
            extended.lineTo(*pt)
        if closed:
            extended.close()
    pen = extended
    pen.stroke(weight, pathops.LineCap.BUTT_CAP, pathops.LineJoin.MITER_JOIN, 2.8)
    pen.convertConicsToQuads(.02)
    pen.simplify()
    field = pathops.Path()
    field.moveTo(-4096, low - weight/2)
    field.lineTo(4096, low - weight/2)
    field.lineTo(4096, high + weight/2)
    field.lineTo(-4096, high + weight/2)
    field.close()
    return pathops.op(pen, field, pathops.PathOp.INTERSECTION)


def drawings():
    result = {' ': dict(path='', advance_width=ADVANCES[' '])}
    for c, path in lines():
        shape = outline(path)
        x, y, r, b = shape.bounds
        width = ADVANCES[c]
        top = 458 if c in 'acegmnopqrsuvwxyzæœ:;' else 694
        foot = {'g': -95, 'j': -109, 'p': -93, 'q': -97, 'y': -139, 'Q': -130,
                '$': -98, ',': -103, ';': -93}.get(c, 0)
        if c == '$':
            top = 735
        if c == '’':
            foot = 534
        if c in '.,':
            top = 44
        if c == '-':
            top, foot = 304, 260
        # Fit the axes before stroking, preserving the incline of the stems.
        weight = 44 if c in '.-' else 36
        scale_x = (width - 69) / (r - x)
        scale_y = (top - foot) / (b - y)
        for _ in range(6):
            shape = outline(path, scale_x, scale_y, weight)
            x, y, r, b = shape.bounds
            sx = (width - 69) / (r - x)
            sy = (top - foot) / (b - y)
            scale_x *= sx
            scale_y *= sy
        pen = SVGPathPen(None, ntos=lambda x: f'{x:.3f}'.rstrip('0').rstrip('.'))
        shape.draw(TransformPen(pen, (sx, 0, 0, -sy, 34-sx*x, top+sy*y)))
        result[c] = dict(path=pen.getCommands(), advance_width=width,
                         preserve_coordinates=True, preserve_commands=True)
    assert set(result) == set(ADVANCES)
    return result


def main():
    from trace_specimen import assemble

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    source = Path(__file__).resolve().parent
    recipe = json.loads((source / 'tracing.json').read_text())
    assemble(source.parent, drawings(), {"'": '’'}, args.output,
             (source / 'features.fea').read_text(), recipe['font_metrics'])


if __name__ == '__main__':
    main()
