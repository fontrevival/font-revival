"""William F. Capitain’s Lithotint. Measure downward from the top of a capital.

100 steps make a capital, excluding the shade. The baseline is at 100.
"""
import pathops
from fontTools.misc.bezierTools import (calcCubicParameters, calcQuadraticParameters,
                                      solveQuadratic, splitCubicAtT, splitQuadraticAtT)
from fontTools.pens.basePen import BasePen
from fontTools.svgLib.path import parse_path
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen


class ExtremaPen(BasePen):
    """Keep TrueType control bounds aligned with CFF ink after conversion."""
    def __init__(self, out):
        super().__init__(None)
        self.out = out

    def _moveTo(self, p):
        self.out.moveTo(p)

    def _lineTo(self, p):
        self.out.lineTo(p)

    def _closePath(self):
        self.out.closePath()

    def _endPath(self):
        self.out.endPath()

    def _curveToOne(self, p1, p2, p3):
        pts = self._getCurrentPoint(), p1, p2, p3
        a, b, c, _ = calcCubicParameters(*pts)
        cuts = sorted({t for i in (0, 1) for t in solveQuadratic(3*a[i], 2*b[i], c[i])
                       if .0001 < t < .9999})
        for segment in splitCubicAtT(*pts, *cuts) if cuts else [pts]:
            self.out.curveTo(*segment[1:])

    def _qCurveToOne(self, p1, p2):
        pts = self._getCurrentPoint(), p1, p2
        a, b, _ = calcQuadraticParameters(*pts)
        roots = {-b[i] / (2*a[i]) for i in (0, 1) if a[i]}
        cuts = sorted(t for t in roots if .0001 < t < .9999)
        for segment in splitQuadraticAtT(*pts, *cuts) if cuts else [pts]:
            self.out.qCurveTo(*segment[1:])


def ink(data):
    shape = pathops.Path()
    parse_path(data, shape.getPen())
    return shape



SHEET = "reference/us-design-patent-D18613-native-sheet-1.png"
SOURCES = {
    'D': SHEET,
    'H': 'reference/marder-luse-1889-hathi-064.png',
    'M': 'reference/marder-luse-1890-p343-lithotint.png',
    'R': 'reference/ryan-1894-leaf-091.jp2',
    'P': 'reference/pacific-coast-blue-book-1896-leaf-506.jp2',
    'C': 'reference/american-type-founders-company-1896-p474.jpg',
}

# Pixel coordinates on the original plates before rotation.
WINDOWS = {
    'A': ('C', [4355, 2223, 4553, 2464]),
    'B': ('P', [1349, 2308, 1482, 2475]),
    'C': ('P', [1763, 1008, 1932, 1243]),
    'D': ('P', [412, 1006, 602, 1241]),
    'E': ('C', [1148, 2215, 1332, 2449]),
    'F': ('C', [1907, 1803, 2077, 2036]),
    'G': ('C', [1551, 2217, 1740, 2449]),
    'H': ('P', [1301, 584, 1502, 818]),
    'I': ('C', [1921, 2218, 2026, 2454]),
    'J': ('D', [1552, 937, 1621, 1023]),
    'K': ('C', [3245, 5180, 3389, 5347]),
    'L': ('C', [1742, 2213, 1922, 2447]),
    'M': ('P', [805, 1006, 1060, 1266]),
    'N': ('P', [218, 583, 428, 822]),
    'O': ('P', [608, 1004, 798, 1242]),
    'P': ('C', [3349, 1411, 3558, 1646]),
    'Q': ('D', [1040, 1128, 1108, 1243]),
    'R': ('R', [608, 2805, 737, 2964]),
    'S': ('P', [1258, 1014, 1441, 1241]),
    'T': ('P', [1439, 1004, 1649, 1240]),
    'U': ('R', [1468, 2794, 1590, 2955]),
    'V': ('M', [902, 3055, 1091, 3293]),
    'W': ('C', [1322, 5767, 1516, 5936]),
    'X': ('D', [560, 1345, 632, 1443]),
    'Y': ('C', [4550, 2216, 4735, 2458]),
    'Z': ('D', [790, 1349, 865, 1435]),
    'C_o': ('M', [157, 2095, 350, 2300]),
    'C_h': ('C', [3892, 5183, 4115, 5384]),
    'T_h': ('R', [231, 3066, 436, 3258]),
    '&': ('C', [2831, 3902, 2963, 4056]),
    'a': ('P', [435, 663, 568, 815]),
    'b': ('C', [2268, 1418, 2412, 1650]),
    'c': ('P', [1671, 1731, 1760, 1873]),
    'd': ('C', [3206, 1814, 3359, 2045]),
    'e': ('C', [2339, 1881, 2470, 2072]),
    'e.alt': ('P', [944, 653, 1079, 819]),
    'f': ('C', [1923, 5179, 2008, 5341]),
    'g': ('C', [2560, 1868, 2702, 2100]),
    'h': ('C', [1594, 1419, 1737, 1706]),
    'i': ('C', [2477, 1814, 2560, 2042]),
    'j': ('D', [1186, 1573, 1226, 1671]),
    'k': ('M', [1881, 3415, 2046, 3675]),
    'l': ('C', [2413, 1416, 2501, 1646]),
    'm': ('P', [959, 2029, 1120, 2180]),
    'n': ('C', [2722, 1864, 2876, 2098]),
    'n.alt': ('M', [833, 3471, 996, 3642]),
    'o': ('P', [1518, 656, 1654, 822]),
    'p': ('R', [995, 927, 1051, 1016]),
    'q': ('D', [617, 1791, 672, 1873]),
    'r': ('P', [832, 660, 931, 815]),
    's': ('P', [1084, 651, 1224, 824]),
    's.alt': ('M', [1374, 2414, 1478, 2570]),
    't': ('P', [566, 614, 669, 815]),
    'u': ('P', [672, 611, 830, 817]),
    'v': ('R', [1015, 1067, 1071, 1145]),
    'w': ('M', [1030, 2382, 1192, 2534]),
    'x': ('R', [450, 1209, 510, 1295]),
    'y': ('H', [3573, 5543, 3734, 5807]),
    'z': ('D', [1600, 1809, 1664, 1885]),
    '1': ('C', [2429, 6092, 2512, 6233]),
    '2': ('C', [2517, 6088, 2628, 6260]),
    '3': ('C', [2628, 6086, 2749, 6256]),
    '4': ('C', [2747, 6078, 2875, 6234]),
    '5': ('C', [2872, 6081, 2991, 6252]),
    '6': ('C', [2992, 6078, 3106, 6235]),
    '7': ('C', [3105, 6088, 3221, 6256]),
    '8': ('C', [3221, 6079, 3340, 6236]),
    '9': ('C', [3339, 6087, 3454, 6256]),
    '0': ('C', [3456, 6089, 3572, 6236]),
    '$': ('C', [2309, 6075, 2429, 6261]),
    '.': ('D', [1393, 2048, 1422, 2081]),
    ',': ('D', [1448, 2049, 1480, 2094]),
    ';': ('D', [1514, 2012, 1546, 2095]),
    ':': ('D', [1580, 2025, 1610, 2083]),
    '-': ('M', [979, 1904, 1064, 1967]),
    '’': ('D', [1709, 2000, 1741, 2041]),
    '!': ('D', [1775, 2003, 1806, 2087]),
    '?': ('D', [1837, 2005, 1888, 2088]),
}

def body(outer, *holes):
    p = ink(outer)
    for hole in holes:
        p = pathops.op(p, ink(hole), pathops.PathOp.DIFFERENCE)
    return p


def inset(p, distance):
    band = pathops.Path()
    band.addPath(p)
    band.stroke(2 * distance, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 2)
    band.convertConicsToQuads(.02)
    return pathops.op(p, band, pathops.PathOp.DIFFERENCE)


def diagonal_segments(pts):
    """Split where the tangent meets the direction of the shade."""
    if len(pts) == 2:
        return [pts]
    if len(pts) == 3:
        a, b, _ = calcQuadraticParameters(*pts)
        den = 2 * (a[0] - a[1])
        t = (b[1] - b[0]) / den if den else 0
        return splitQuadraticAtT(*pts, t) if .0001 < t < .9999 else [pts]
    a, b, c, _ = calcCubicParameters(*pts)
    roots = solveQuadratic(3*(a[0] - a[1]), 2*(b[0] - b[1]), c[0] - c[1])
    cuts = sorted({t for t in roots if .0001 < t < .9999})
    return splitCubicAtT(*pts, *cuts) if cuts else [pts]


def shade(p):
    """Sweep a ruled face to the lower right, joining the edges of pointed tips."""
    result = pathops.Path()
    pen = result.getPen()
    for ring in p.contours:
        prev = None
        for cmd, args in ring.segments:
            if cmd == 'moveTo':
                start = point = args[0]
                continue
            if cmd == 'closePath':
                if point == start:
                    break
                cmd, args = 'lineTo', (start,)
            for seg in diagonal_segments((point,) + args):
                x, y = seg[0]
                r, b = seg[-1]
                shift = 4.8 if r - x < b - y else 0
                curve = [(i + shift, j + shift) for i, j in seg]
                if prev is None:
                    pen.moveTo(curve[0])
                elif shift != prev:
                    pen.lineTo(curve[0])
                getattr(pen, cmd)(*curve[1:])
                prev = shift
            point = args[-1]
        pen.closePath()
    result.simplify()
    return result


def fill(p):
    """Cast the connected shade and clip the ruled tint inside its white margin."""
    if isinstance(p, tuple):
        back, front = p
        united = pathops.op(fill(back), front, pathops.PathOp.DIFFERENCE)
        return pathops.op(united, fill(front), pathops.PathOp.UNION)
    shadow = shade(p)
    frame = pathops.op(shadow, inset(p, 1.18), pathops.PathOp.DIFFERENCE)
    stripes = pathops.Path()
    pen = stripes.getPen()
    for i in range(-6, 52):
        y = 1.8 + i * (100 / 34)
        pen.moveTo((-10, y))
        pen.lineTo((178, y))
        pen.lineTo((178, y + 1.12))
        pen.lineTo((-10, y + 1.12))
        pen.closePath()
    tint = pathops.op(inset(p, 2.58), stripes, pathops.PathOp.INTERSECTION)
    for part in tint.contours:
        x, y, r, b = part.bounds
        if r - x >= 2.45 and b - y > .85 and part.area > 2.3:
            frame.addPath(part)
    return frame


def letters():
    yield 'A', body(
        'M1 101 C0 80 8 75 13 66 C17 58 13 49 17 39 C22 28 22 28 22 15 '
        'Q22 5 36 3 L55 1 C78 -2 61 16 65 36 C67 52 69 57 81 72 '
        'Q93 87 75 96 C55 108 62 84 52 76 C46 70 33 71 31 81 '
        'C28 96 25 93 13 101 Q1 114 1 101 Z',
        'M41 27 C36 34 29 44 35 55 Q38 60 47 56 C57 53 48 30 41 27 Z')
    yield 'B', body(
        'M4 15 C0 -4 11 0 24 6 Q37 -2 55 2 C80 6 87 39 65 50 '
        'C98 63 83 100 58 104 Q48 106 36 101 C22 95 1 110 1 100 '
        'L3 76 C3 60 13 58 13 42 Q13 35 4 15 Z',
        'M40 20 C30 28 34 46 46 42 C58 41 51 14 40 20 Z',
        'M37 60 C28 71 30 91 46 90 Q59 90 55 70 Q50 52 37 60 Z')
    yield 'C', body(
        'M8 18 Q23 -4 34 1 Q45 4 54 1 Q74 -2 71 8 '
        'C69 19 79 39 69 35 C52 29 41 5 32 17 C26 24 30 40 28 55 '
        'Q25 84 43 84 Q48 75 57 70 C67 63 73 50 72 68 '
        'C74 98 60 97 40 100 Q12 104 9 84 Q5 70 4 69 L1 48 Q0 40 8 18 Z')
    yield 'D', body(
        'M3 20 C-1 8 5 -2 15 2 Q21 5 30 2 C57 -4 72 11 78 31 '
        'Q87 50 82 63 L78 84 Q76 99 50 100 Q38 103 28 98 '
        'C18 93 3 108 1 97 C-1 88 16 73 9 57 Q5 48 8 40 Q10 35 3 20 Z',
        'M32 17 C24 22 35 35 32 49 C30 60 27 84 38 85 '
        'Q62 88 56 63 C53 51 52 31 49 26 Q42 14 32 17 Z')
    yield 'E', body(
        'M4 13 Q15 -3 28 2 Q41 7 48 4 Q65 -4 69 6 '
        'L78 25 C82 32 70 34 61 28 Q37 8 32 21 Q27 31 38 36 '
        'Q49 29 56 41 C63 57 63 69 51 62 Q35 53 31 61 C24 70 30 84 40 79 '
        'Q52 68 68 81 Q82 92 79 101 Q78 103 66 99 Q60 96 51 100 '
        'C39 105 29 96 18 99 C0 101 0 81 6 68 Q19 48 8 33 Q-2 20 4 13 Z')
    yield 'F', body(
        'M4 14 C-5 -12 25 7 38 6 C56 -3 80 -1 72 14 '
        'C65 30 75 48 65 46 C52 43 52 20 38 17 C27 14 25 35 36 39 '
        'Q52 34 52 48 C56 68 54 77 43 68 Q28 57 31 75 '
        'C32 86 49 85 45 98 Q43 104 36 100 Q32 96 25 99 '
        'C8 107 1 95 1 79 C1 68 15 63 10 48 Q6 39 9 26 Q10 21 4 14 Z')
    yield 'G', body(
        'M8 20 C29 -3 37 -1 49 4 Q73 -5 77 7 Q72 19 71 28 '
        'C66 47 45 2 34 21 Q30 27 29 49 C26 72 32 88 50 85 '
        'C63 82 64 62 48 66 Q42 68 40 56 C39 51 43 54 52 52 '
        'Q67 46 78 53 C89 58 73 77 81 93 Q87 103 74 99 Q61 95 54 97 '
        'C22 112 -6 83 3 61 C9 48 0 37 8 20 Z')
    yield 'H', body(
        'M1 2 C12 6 30 -5 36 5 C39 10 26 32 41 36 '
        'C57 41 61 31 54 13 Q48 -1 65 3 C81 -4 94 9 83 26 '
        'Q73 42 79 59 C84 72 90 98 82 100 Q77 101 69 99 '
        'C61 97 50 104 52 94 C55 72 61 52 43 54 '
        'Q29 54 34 71 C35 84 49 98 40 101 Q35 103 24 99 '
        'Q20 98 12 100 C-4 101 10 76 13 65 Q15 58 11 42 '
        'C8 34 15 28 7 15 Q1 6 1 2 Z')
    yield 'I', body(
        'M10 26 Q3 6 20 5 C27 7 38 -3 41 3 C45 9 35 19 37 40 '
        'C39 60 30 67 39 81 Q47 100 31 99 C20 96 2 110 1 98 '
        'C0 89 19 78 14 70 C9 62 19 40 10 26 Z')
    yield 'J', body(
        'M26 8 Q42 11 51 6 C69 -1 71 1 80 12 Q87 20 75 32 '
        'Q70 39 75 63 Q82 86 71 91 L48 102 Q33 109 12 94 '
        'Q-8 83 6 60 Q12 47 24 55 Q45 61 37 69 L29 77 '
        'C29 86 47 94 47 72 L47 38 Q48 29 40 27 Q16 13 26 8 Z')
    yield 'K', body(
        'M2 23 Q-2 1 9 4 C19 6 30 -4 35 4 C32 17 30 25 33 45 '
        'Q58 35 52 15 Q50 6 63 1 Q76 6 85 7 Q99 10 80 29 '
        'C55 51 60 52 75 74 L89 99 C93 113 72 99 66 101 '
        'Q49 112 51 93 Q54 76 39 64 Q28 70 34 90 C40 113 27 98 18 100 '
        'C-1 110 -3 98 6 77 Q18 59 2 23 Z')
    yield 'L', body(
        'M5 19 Q-4 9 9 3 Q18 -1 30 5 C39 8 47 -1 52 5 '
        'Q57 13 42 18 C21 22 39 41 31 62 C29 90 53 86 55 69 '
        'L57 53 C58 38 76 36 73 47 Q68 63 77 75 Q83 86 75 97 '
        'Q70 103 52 99 Q38 95 22 101 C5 107 -3 90 6 78 '
        'Q12 71 10 56 C10 36 11 27 5 19 Z')
    yield 'M', body(
        'M5 15 Q5 -8 22 4 Q29 9 36 4 Q50 0 49 9 Q48 28 59 43 '
        'Q70 27 70 12 Q70 -2 86 5 C94 10 100 -4 109 3 Q115 9 109 28 '
        'C105 46 111 56 109 68 Q105 88 112 110 Q116 120 103 112 '
        'C90 102 73 101 82 78 Q90 58 83 37 C70 59 67 60 72 86 '
        'Q76 95 61 104 C48 101 49 85 45 66 Q43 53 32 37 '
        'C29 56 26 71 37 82 C46 98 36 107 26 102 Q18 98 11 102 '
        'Q-5 108 5 87 C14 68 11 69 10 43 Q10 30 5 15 Z')
    yield 'N', body(
        'M8 22 Q0 10 11 3 C24 -4 25 5 35 2 Q44 0 43 10 '
        'Q43 31 66 43 Q69 32 56 19 C50 10 51 -1 63 3 '
        'C75 7 83 -4 89 3 Q95 9 86 22 C80 48 85 39 83 58 '
        'Q81 72 90 96 C96 110 87 101 74 101 Q60 99 58 89 '
        'Q57 60 36 47 C32 76 36 75 46 87 Q56 107 38 101 '
        'Q30 97 17 101 C5 105 -6 94 6 83 Q17 74 16 53 Q17 32 8 22 Z')
    yield 'O', body(
        'M13 24 Q23 -4 47 1 Q56 3 65 12 Q88 30 82 64 '
        'Q81 72 72 80 C62 94 59 104 40 103 Q28 103 12 87 '
        'Q-2 61 2 47 Z',
        'M34 21 Q26 26 25 57 Q26 81 41 89 Q49 89 56 58 '
        'C60 50 54 36 51 26 Q44 11 34 21 Z')
    yield 'P', body(
        'M4 14 Q-3 -3 12 3 Q25 8 34 3 C55 -4 89 10 91 28 '
        'C97 52 77 68 59 61 Q41 54 47 76 C49 87 75 87 70 97 '
        'Q60 96 53 99 Q47 103 41 99 Q35 94 25 99 '
        'C9 108 3 91 14 84 Q25 77 20 63 C15 47 29 22 13 21 Q8 21 4 14 Z',
        'M51 15 C41 20 41 45 52 49 C69 54 77 28 60 18 Q55 15 51 15 Z')
    yield 'Q', body(
        'M12 24 C24 -8 46 -6 66 12 Q84 23 81 42 L81 79 '
        'Q81 91 62 101 C52 106 76 106 84 120 Q62 136 39 125 '
        'Q36 121 40 109 Q25 102 11 91 C-3 74 -1 48 12 24 Z',
        'M43 20 Q37 23 31 45 C26 55 29 87 42 87 Q56 84 54 66 '
        'C52 50 59 14 43 20 Z')
    yield 'R', body(
        'M2 12 Q-3 -3 10 2 Q21 6 31 2 Q54 -3 68 9 '
        'C87 26 83 46 61 55 Q67 58 71 74 C74 83 86 83 83 95 '
        'Q81 100 74 99 C53 106 52 94 51 79 Q50 58 37 59 '
        'Q27 63 35 100 C19 96 -3 111 5 88 Q13 73 8 57 '
        'C5 45 16 26 2 12 Z',
        'M33 15 C29 22 29 51 46 45 Q54 44 51 24 Q47 13 33 15 Z')
    yield 'S', body(
        'M7 15 Q32 -6 45 3 Q52 8 62 5 C79 0 79 14 66 25 '
        'C54 34 33 8 26 23 Q19 35 34 37 Q45 39 48 43 '
        'C59 40 76 41 76 57 Q76 68 79 84 Q75 106 55 98 '
        'Q45 95 39 95 C23 100 11 91 1 92 Q3 84 6 70 '
        'C10 50 43 79 51 78 C68 79 64 59 47 58 Q32 55 10 42 Q-1 29 7 15 Z')
    yield 'T', body(
        'M2 26 Q13 -5 27 3 Q45 11 60 3 C85 -8 97 35 91 35 '
        'C81 36 72 19 55 19 Q54 43 51 63 C48 88 76 78 77 99 '
        'C76 108 58 96 48 100 Q28 108 24 94 Q18 80 27 65 '
        'Q37 46 37 19 C28 19 10 39 4 35 Q0 34 2 26 Z')
    yield 'U', body(
        'M2 3 Q3 -1 22 6 C43 -7 48 6 34 19 Q25 24 29 48 '
        'C31 61 21 80 34 84 Q52 88 51 57 L51 36 Q53 21 46 8 '
        'Q42 -4 60 6 C86 -8 79 10 73 20 Q70 24 73 37 '
        'C77 49 69 56 73 67 C78 81 68 84 47 97 Q28 107 11 92 '
        'Q-3 82 3 67 Q9 51 6 30 Q9 18 2 12 Z')
    yield 'V', body(
        'M5 0 Q9 0 20 4 C31 -2 51 0 43 14 Q38 28 40 48 Q46 66 45 76 '
        'C55 51 52 29 78 5 Q88 -3 81 21 Q82 51 70 67 '
        'C57 82 79 92 68 99 Q62 103 50 100 Q45 97 33 99 '
        'C16 106 6 100 17 88 Q28 78 19 58 C13 42 24 25 13 17 Q5 11 5 0 Z')
    yield 'W', body(
        'M12 7 Q12 -3 21 2 L38 7 C48 8 32 28 40 61 Q46 46 49 40 '
        'C50 29 41 8 57 2 C69 -2 83 11 79 25 Q76 38 86 61 '
        'Q96 36 88 15 C82 -2 92 -1 101 4 Q105 6 121 5 '
        'Q135 6 123 24 C118 31 119 53 110 68 Q102 85 115 91 '
        'Q124 107 108 106 C98 102 96 107 83 106 '
        'C67 104 74 91 72 78 Q71 68 61 53 Q49 70 54 86 '
        'Q59 103 48 104 Q39 106 26 102 C19 103 -5 111 12 90 '
        'Q22 82 19 73 L10 35 Q-5 6 6 7 Z')
    yield 'X', body(
        'M1 3 Q4 -1 19 5 Q36 0 39 10 Q37 19 46 32 '
        'Q54 25 54 9 Q59 -2 72 7 L87 16 Q90 19 78 29 '
        'Q66 37 66 49 Q66 65 86 84 Q96 104 75 106 '
        'Q63 108 60 122 Q47 117 51 98 Q52 81 47 70 Q39 73 40 102 '
        'C32 109 23 101 12 104 Q0 109 2 102 L4 83 '
        'C16 86 23 71 22 49 C22 27 0 24 1 3 Z')
    yield 'Y', body(
        'M1 9 Q1 -3 12 3 Q21 9 29 3 Q41 -3 32 17 Q28 29 40 41 '
        'Q52 25 48 7 C46 -2 54 6 63 5 C79 -3 88 8 69 24 '
        'Q47 41 48 69 C48 88 69 82 69 101 C69 116 50 96 42 97 '
        'Q18 109 17 89 Q17 85 24 77 C34 52 0 35 1 9 Z')
    yield 'Z', body(
        'M16 8 Q18 -1 34 4 Q55 11 76 4 C91 -2 96 13 86 24 '
        'L46 78 Q40 88 58 84 Q68 76 72 58 C77 47 90 53 89 65 '
        'Q94 93 89 101 Q85 106 69 102 Q63 100 52 103 Q41 107 30 101 '
        'C21 98 -4 111 2 97 L55 24 Q46 10 24 36 Q11 47 14 33 Z')
    yield '&', body(
        'M25 42 C4 23 25 19 37 5 Q45 -4 61 10 '
        'Q85 26 55 48 Q58 50 60 56 L75 40 L96 57 Q78 62 71 73 '
        'C102 93 82 104 57 120 Q62 104 59 91 Q44 109 22 95 '
        'Q-21 77 25 42 Z',
        'M40 25 Q42 33 49 35 Q54 18 45 17 Q39 17 40 25 Z',
        'M33 55 Q18 73 31 81 Q43 87 49 74 Z')
    yield 'C_o', (
        body('M6 30 Q14 9 34 2 Q44 -2 52 6 L60 6 '
             'C73 -3 84 2 77 16 Q72 27 71 43 Q66 40 58 28 '
             'C33 1 32 39 32 56 Q30 84 54 95 Q67 98 78 114 '
             'C86 128 114 109 114 130 Q92 136 74 133 L40 118 '
             'C0 104 -5 52 6 30 Z'),
        body('M66 60 Q68 44 90 37 Q103 31 122 52 Q131 59 125 76 '
             'Q125 111 102 105 C92 102 80 110 71 102 Q63 94 66 79 Z',
             'M89 61 Q87 94 92 95 C103 100 111 53 101 50 Q90 50 89 61 Z'))
    yield 'C_h', (
        body('M1 55 Q0 20 18 10 Q32 -2 44 3 Q51 8 59 3 Q71 -3 72 10 '
             'C73 20 91 41 74 37 C64 35 44 11 35 20 C22 34 25 75 51 81 '
             'Q70 85 77 100 Q81 117 96 124 C84 134 68 120 55 111 '
             'C44 103 28 113 16 96 Q2 73 1 55 Z'),
        body('M89 9 Q78 -1 92 3 Q102 9 115 7 Q113 13 112 41 '
             'C127 30 155 42 146 65 C140 82 157 94 138 108 '
             'Q126 118 132 129 C123 131 111 120 120 106 Q130 96 126 67 '
             'C131 38 108 45 112 69 C111 83 119 102 102 101 '
             'Q76 107 89 93 C100 84 89 65 94 36 Q96 15 89 9 Z'))
    yield 'T_h', (
        body('M6 18 C7 -9 35 7 59 9 Q78 13 110 5 Q127 2 141 10 '
             'Q83 29 54 25 Q51 63 61 81 C69 100 57 108 44 104 '
             'C30 99 15 110 10 104 Q7 99 23 83 C37 76 37 55 35 26 '
             'Q33 18 13 36 Q-7 48 6 18 Z'),
        body('M75 10 Q69 -2 84 1 L107 5 L102 39 Q121 23 134 45 '
             'Q139 51 133 69 C130 90 136 78 131 101 Q130 116 135 126 '
             'Q109 122 111 95 L113 59 C113 45 95 49 100 66 '
             'Q97 78 101 95 C100 103 93 97 89 98 Q80 102 74 98 '
             'Q83 85 80 63 Q77 54 81 28 Q83 15 75 10 Z'))
    yield 'a', body(
        'M3 37 C5 30 14 40 23 36 Q32 30 46 38 Q55 43 50 59 '
        'C46 75 44 84 57 88 C59 99 44 102 32 90 Q26 100 16 98 '
        'Q4 97 3 87 C0 73 -2 62 14 57 Q35 56 32 45 Q30 40 21 47 '
        'Q11 55 3 37 Z',
        'M31 65 C16 65 14 78 22 85 Q32 85 31 65 Z')
    yield 'b', body(
        'M3 3 C9 -2 14 5 34 8 Q25 18 28 40 Q42 26 55 48 '
        'C63 60 61 80 57 87 Q51 95 38 100 C31 105 18 95 8 84 '
        'C14 63 6 59 9 43 Q15 24 7 17 Q0 8 3 3 Z',
        'M34 45 Q16 66 31 89 Q55 75 34 45 Z')
    yield 'c', body(
        'M1 58 Q0 51 10 45 Q29 32 34 38 Q42 42 49 49 '
        'C57 59 42 74 32 68 C28 66 34 51 25 54 Q22 55 22 69 '
        'Q18 92 35 98 Q44 100 52 116 Q59 129 43 122 '
        'C30 109 3 110 1 96 Q0 89 2 82 Q4 76 1 58 Z')
    yield 'd', body(
        'M19 8 C35 9 46 -4 56 3 Q64 6 60 18 Q57 27 59 49 '
        'C60 71 55 79 64 92 Q69 103 60 99 Q48 94 32 100 '
        'C20 101 1 89 1 70 Q0 54 17 38 Q26 27 41 41 '
        'L40 24 Q22 19 19 8 Z',
        'M21 51 Q16 58 20 80 Q31 97 40 84 Q44 78 42 59 '
        'C42 45 25 37 21 51 Z')
    yield 'e', body(
        'M1 62 C-2 46 21 37 26 36 Q31 36 48 49 Q56 56 47 63 '
        'C38 70 19 70 24 83 Q25 86 36 90 Q43 92 52 112 '
        'Q56 124 42 115 C29 103 11 106 6 91 Q3 83 1 62 Z',
        'M20 68 Q38 62 29 50 C21 39 13 57 20 68 Z')
    yield 'e.alt', body(
        'M2 42 C2 27 13 32 25 35 C34 39 50 27 56 33 Q50 40 49 51 '
        'C39 51 24 38 22 54 Q21 62 31 58 Q38 55 37 72 '
        'Q37 78 31 75 C19 66 16 96 34 87 Q46 74 57 97 Q62 106 47 101 '
        'Q36 95 23 98 C10 103 -1 107 1 92 Q8 69 2 42 Z')
    yield 'f', body(
        'M7 17 Q8 11 28 2 C34 -1 36 6 44 4 Q55 0 49 31 '
        'C44 30 32 7 26 17 Q19 26 37 34 Q46 38 42 50 Q37 49 33 50 '
        'L32 77 C32 88 55 95 43 101 Q41 102 31 100 '
        'C17 103 1 100 10 85 Q15 80 12 52 C3 53 -5 31 11 35 Z')
    yield 'g', body(
        'M2 61 C1 49 18 29 26 32 Q35 31 43 40 Q43 23 53 27 '
        'C67 36 50 66 58 89 Q67 122 37 125 C26 121 6 129 1 125 '
        'Q0 122 8 115 C19 97 20 108 34 112 Q41 114 40 94 '
        'Q17 110 11 92 Q10 85 2 61 Z',
        'M26 50 Q23 58 27 85 Q32 102 44 71 C51 39 34 33 26 50 Z')
    yield 'h', body(
        'M4 11 Q-3 -8 23 6 Q37 11 30 20 Q27 24 28 39 '
        'C41 20 63 44 61 51 Q56 69 60 82 C63 103 31 103 40 118 '
        'C49 133 29 128 22 121 Q15 112 28 104 C49 93 36 84 40 61 '
        'C43 43 24 38 26 58 Q25 74 27 86 Q29 95 21 94 '
        'C15 95 -4 108 3 95 Q12 84 8 57 Q6 47 10 29 Q13 20 4 11 Z')
    yield 'i', body(
        'M3 11 Q18 -2 24 10 C30 21 12 34 4 21 Q1 14 3 11 Z '
        'M3 30 Q2 24 12 32 Q27 40 22 46 C17 58 24 58 21 74 '
        'Q19 84 29 92 Q37 104 24 100 C13 97 -5 105 3 85 '
        'C10 71 -2 64 5 46 Q8 40 3 30 Z')
    yield 'j', body(
        'M15 5 C22 -1 37 0 39 10 Q42 19 31 19 Q10 18 15 5 Z '
        'M7 39 Q19 36 23 29 Q48 30 38 41 C34 49 38 75 36 84 '
        'Q35 88 40 96 Q45 110 37 114 L23 124 Q8 130 1 123 '
        'Q20 105 20 81 C20 55 21 47 7 39 Z')
    yield 'k', body(
        'M1 6 Q7 4 25 0 Q33 0 39 7 Q30 11 30 21 L32 56 Q45 47 42 33 '
        'C41 26 46 33 64 33 Q75 34 58 46 Q40 59 55 75 '
        'C63 87 58 93 70 106 Q78 120 58 113 Q47 108 40 85 '
        'Q35 76 27 75 C24 83 38 105 24 99 Q20 97 10 100 Q0 99 6 87 '
        'Q12 76 7 60 Q5 51 9 36 Q13 18 1 6 Z')
    yield 'l', body(
        'M1 3 C2 -4 12 6 27 5 Q33 7 30 17 Q27 29 30 58 '
        'Q32 74 31 86 C35 100 34 102 26 99 Q22 96 15 100 '
        'C2 105 0 89 9 81 Q13 77 10 59 L14 23 Q14 18 1 3 Z')
    yield 'm', body(
        'M1 36 Q4 29 21 44 Q36 23 57 45 Q67 29 78 36 '
        'Q101 45 100 59 Q94 78 100 96 C113 125 102 140 96 125 '
        'C89 106 70 107 75 91 Q85 50 69 49 C60 52 57 81 69 91 '
        'Q63 103 53 105 Q37 98 41 84 Q46 68 40 53 '
        'C32 39 19 64 27 78 C31 86 43 111 25 103 Q22 101 12 103 '
        'C-2 108 7 84 9 75 Q11 50 1 36 Z')
    yield 'n', body(
        'M3 34 Q-1 20 11 28 Q17 32 24 42 C36 26 47 38 56 43 '
        'Q69 52 63 74 Q58 94 65 107 C73 123 44 142 41 117 '
        'Q48 100 45 93 Q42 81 46 68 C54 39 26 39 26 59 '
        'L26 82 Q36 107 21 100 Q15 98 8 101 Q-3 95 5 88 '
        'Q12 82 8 65 C8 55 13 47 3 34 Z')
    yield 'n.alt', body(
        'M2 37 C7 34 19 25 24 34 Q29 38 34 34 Q40 24 58 38 '
        'Q79 54 62 82 Q55 91 68 92 Q76 105 62 101 '
        'Q55 99 49 102 C36 108 41 92 47 78 C58 42 29 32 29 62 '
        'C26 79 43 104 29 101 Q23 98 16 101 Q2 106 7 92 '
        'Q15 79 11 50 Q-1 44 2 37 Z')
    yield 'o', body(
        'M4 51 C11 45 22 31 31 31 Q41 31 54 45 '
        'Q63 54 55 82 Q52 102 41 100 Q36 98 24 101 '
        'C12 106 2 100 4 81 C5 69 -3 60 4 51 Z',
        'M23 45 C15 51 22 60 21 78 C18 98 30 94 36 81 '
        'Q45 66 37 47 Q34 38 23 45 Z')
    yield 'p', body(
        'M2 22 Q13 25 24 43 C41 26 67 60 64 75 Q62 112 29 101 '
        'Q25 113 39 121 C50 133 30 127 14 131 Q-1 133 3 118 '
        'Q10 66 2 22 Z',
        'M30 54 Q24 76 30 90 C39 103 48 84 43 63 Q38 43 30 54 Z')
    yield 'q', body(
        'M10 42 Q21 24 34 37 Q40 44 61 35 C54 61 53 84 61 112 '
        'Q72 134 49 128 Q22 140 25 124 Q38 108 38 99 '
        'C1 117 -8 74 10 42 Z',
        'M20 54 L21 83 C24 106 39 88 38 64 Q35 37 20 54 Z')
    yield 'r', body(
        'M3 33 Q12 35 18 40 C33 27 46 36 42 49 Q36 71 20 50 '
        'Q14 78 26 81 Q38 86 35 99 Q29 95 20 99 '
        'C4 105 -4 92 4 75 C9 65 3 54 5 47 Z')
    yield 's', body(
        'M3 45 Q22 26 36 31 Q66 41 49 53 Q37 61 35 48 '
        'C34 36 17 43 26 52 Q35 58 48 63 '
        'C72 75 56 107 38 101 Q31 99 22 101 Q0 111 3 87 '
        'C-4 58 7 74 14 80 Q34 96 40 89 Q40 84 18 77 Q-1 65 3 45 Z')
    yield 's.alt', body(
        'M2 52 C3 41 22 26 33 32 Q72 47 52 58 '
        'C34 61 42 39 27 44 Q13 54 44 66 C65 75 71 106 50 116 '
        'Q35 123 2 130 Q3 119 1 102 C2 83 24 123 38 104 '
        'Q45 96 14 83 Q0 73 2 52 Z')
    yield 't', body(
        'M16 13 C23 10 26 22 27 36 L38 34 Q40 43 36 50 L26 50 '
        'C33 74 26 98 40 90 C50 93 24 109 15 96 '
        'C3 91 17 63 13 47 Q-1 50 2 43 Q5 37 15 37 Q19 28 16 13 Z')
    yield 'u', body(
        'M12 16 Q16 3 19 16 Q21 24 25 32 C29 41 18 47 25 70 '
        'C30 105 50 84 44 52 Q44 46 34 40 Q27 30 38 32 '
        'Q49 36 57 32 C69 32 59 44 60 60 Q58 82 64 89 '
        'C81 107 57 95 50 99 Q45 100 41 94 Q25 106 11 94 '
        'C-5 81 1 57 9 45 Q15 34 12 16 Z')
    yield 'v', body(
        'M1 28 C12 33 33 18 28 36 Q24 48 34 67 '
        'Q41 18 57 11 Q64 12 63 31 C68 59 45 52 51 78 '
        'Q56 89 30 101 Q21 104 20 87 C17 73 0 56 1 28 Z')
    yield 'w', body(
        'M3 34 Q7 29 14 36 C26 27 45 37 33 46 Q23 58 33 79 '
        'Q41 70 42 50 Q51 24 70 39 C78 43 73 57 73 65 '
        'Q88 52 83 31 Q78 18 90 11 Q94 25 104 36 '
        'C116 54 75 64 94 86 C101 96 87 108 78 105 Q67 103 63 85 '
        'L55 72 C41 92 56 111 30 105 Q21 103 11 81 '
        'Q-2 67 7 50 Q1 46 3 34 Z')
    yield 'x', body(
        'M2 46 C2 39 15 43 19 38 Q32 35 31 58 '
        'Q46 27 62 23 Q64 43 59 52 Q39 67 52 81 '
        'C58 93 84 103 61 111 L42 126 Q36 112 34 96 '
        'Q32 88 28 90 C31 109 23 93 7 102 Q1 103 2 94 '
        'C16 76 24 58 2 46 Z')
    yield 'y', body(
        'M1 22 Q1 2 8 10 Q10 27 19 31 Q33 39 40 59 Q49 42 37 25 '
        'Q47 30 62 30 C76 39 54 44 50 58 Q41 86 54 109 '
        'C63 128 14 127 2 125 Q29 112 29 99 Q34 75 13 56 Q1 38 1 22 Z')
    yield 'z', body(
        'M13 38 Q22 40 59 38 Q77 42 52 62 L25 91 Q38 105 61 101 '
        'Q75 101 62 124 Q56 135 42 123 L23 108 Q15 103 1 100 '
        'L1 82 L35 53 Q23 55 12 63 Z')
    yield '1', body(
        'M2 46 Q16 33 23 20 C28 9 43 11 41 25 Q37 47 41 65 '
        'L48 94 Q40 91 29 95 C20 101 5 96 10 84 Q19 76 18 62 '
        'Q18 54 23 41 Q17 44 2 46 Z')
    yield '2', body(
        'M4 23 Q10 13 30 6 Q40 6 62 18 C75 23 71 49 53 55 '
        'Q29 65 20 80 Q34 79 51 90 Q56 86 61 83 Q76 79 65 96 '
        'L57 113 C51 113 49 108 30 101 C7 94 -6 84 9 68 L37 42 '
        'Q48 24 33 21 Q17 25 30 36 Q27 40 16 38 C3 35 -3 34 4 23 Z')
    yield '3', body(
        'M8 17 Q13 2 27 9 Q32 12 45 11 Q58 7 71 34 L55 52 '
        'Q70 60 77 71 L52 110 C45 118 27 107 20 104 Q12 101 1 104 '
        'C1 98 8 78 21 88 Q36 98 41 91 Q48 84 48 77 '
        'C43 72 17 57 25 53 Q50 43 45 29 Q37 10 25 33 Q18 48 13 33 Z')
    yield '4', body(
        'M15 4 Q45 -2 40 11 Q30 24 38 62 Q42 47 50 37 '
        'Q54 32 54 23 C65 22 65 35 64 60 Q76 55 81 61 Q79 72 63 75 '
        'Q78 103 62 97 Q53 93 43 97 C22 103 23 82 42 80 '
        'Q39 72 21 75 C0 79 -5 67 9 53 Q14 48 17 31 Q18 23 25 14 Z')
    yield '5', body(
        'M12 11 C22 9 53 7 66 2 C83 -2 48 26 27 35 Q22 37 26 40 '
        'Q51 22 67 51 C84 72 67 90 54 101 Q40 118 27 109 '
        'C11 104 -6 103 3 80 Q8 62 26 88 C34 104 59 72 43 61 '
        'Q38 56 27 63 Q15 71 7 57 C3 49 14 41 10 25 Q6 15 12 11 Z')
    yield '6', body(
        'M7 24 Q25 11 44 6 Q51 5 61 0 C70 15 40 25 31 37 '
        'Q42 30 53 39 Q71 49 71 56 C74 71 59 86 42 96 '
        'Q35 103 24 95 C8 88 5 79 5 65 Q5 50 1 42 Q-2 28 15 32 Z',
        'M26 50 C19 58 25 80 38 79 Q53 73 42 52 Q35 44 26 50 Z')
    yield '7', body(
        'M4 31 C-4 17 9 4 24 9 Q38 14 53 9 Q70 4 73 21 '
        'Q61 35 54 51 Q39 70 44 81 Q49 92 34 93 Q23 93 10 110 '
        'C2 118 -3 106 6 97 Q15 85 16 69 C17 53 33 49 44 29 '
        'C50 19 28 23 21 36 Q15 52 10 42 Z')
    yield '8', body(
        'M5 23 Q9 12 27 10 Q52 6 58 2 Q68 -2 57 13 '
        'L33 29 C29 33 30 36 34 38 Q48 34 59 21 Q65 15 68 21 '
        'C71 26 59 38 52 46 Q80 59 74 71 L64 94 Q60 101 41 97 '
        'C20 94 12 92 8 80 Q-5 61 7 56 L17 49 Q-2 37 5 23 Z',
        'M39 55 C23 62 20 83 36 83 Q53 85 50 67 Q49 62 39 55 Z')
    yield '9', body(
        'M4 36 C15 22 25 -1 42 9 L65 24 Q73 29 70 47 L68 71 '
        'L40 97 Q29 109 8 113 C-4 116 0 105 12 98 Q22 92 28 79 '
        'Q19 73 6 54 Q-1 46 4 36 Z',
        'M34 24 C19 26 19 54 36 62 C53 51 45 26 34 24 Z')
    yield '0', body(
        'M4 30 Q12 16 32 6 Q44 -1 56 15 L69 32 Q74 42 66 66 '
        'C56 106 49 92 24 91 Q4 91 5 65 C6 54 -1 44 4 30 Z',
        'M24 26 Q20 33 24 52 C26 59 22 81 36 80 '
        'C50 80 52 25 36 20 Q29 17 24 26 Z')
    yield '$', body(
        'M30 4 Q29 -9 36 -8 Q42 -8 41 1 Q44 11 61 6 Q64 17 52 20 '
        'Q39 22 40 34 Q64 37 70 55 Q80 77 59 83 '
        'L40 94 Q40 101 43 105 Q44 111 29 111 Q25 110 30 94 '
        'Q23 78 2 80 Q12 59 31 70 L31 45 C-3 37 0 16 30 4 Z',
        'M30 20 Q19 19 23 31 Q25 35 30 33 Z',
        'M40 47 L40 71 C55 75 57 45 40 47 Z')
    dot = 'M1 88 Q12 67 22 80 C39 93 14 113 1 93 Z'
    tail = 'M5 90 Q3 75 18 77 Q32 82 29 98 Q27 114 1 120 Q14 112 16 97 Z'
    yield '.', body(dot)
    yield ',', body(tail)
    yield '’', body(tail).transform(1, 0, 0, 1, 0, -74)
    yield ':', body(dot + ' M2 50 Q11 34 21 39 Q36 50 22 61 Q11 69 2 56 Z')
    yield ';', body(tail + ' M2 50 Q11 34 21 39 Q36 50 22 61 Q11 69 2 56 Z')
    yield '-', body(
        'M6 53 C12 35 29 60 38 51 C48 38 57 37 51 58 L44 72 '
        'C38 76 29 65 21 67 Q-9 86 6 53 Z')
    yield '!', body(
        'M1 10 L30 3 Q21 40 18 73 L12 74 C12 57 11 19 1 17 Z '
        'M2 93 Q9 84 18 83 L27 93 Q21 102 10 102 Z')
    yield '?', body(
        'M1 12 Q42 -6 55 18 C70 40 38 49 30 53 Q20 63 32 73 '
        'Q17 74 9 66 Q14 63 9 59 Q13 50 28 44 Q44 36 38 21 '
        'Q30 11 19 32 Q15 38 4 38 L18 20 Q4 26 1 12 Z '
        'M10 90 Q23 74 33 92 Q20 111 10 98 Z')

METRICS = dict(cap_height=700, x_height=470, ascent=795, descent=-295,
               win_ascent=795, win_descent=295, line_gap=45)
ALIASES = {"'": '’'}
ORDER = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789&$.,:;-’!?'
OPTIONS = ('e.alt', 'n.alt', 's.alt', 'C_o', 'C_h', 'T_h')


def drawings(sequence):
    shapes = dict(letters())
    result, windows = {}, {}
    for ch in sequence:
        shape = fill(shapes[ch])
        left, _, right, _ = shape.bounds
        side = 37 if ch in '.,:;-’!?' else 23 if ch[0].isupper() else 19
        pen = SVGPathPen(None, ntos=lambda x: f'{x:.3f}'.rstrip('0').rstrip('.'))
        shape.draw(TransformPen(ExtremaPen(pen), (7, 0, 0, -7, side-7*left, 700)))
        result[ch] = dict(path=pen.getCommands(), advance_width=round(7*(right-left))+2*side,
                          preserve_coordinates=True, preserve_commands=True)
        source, box = WINDOWS[ch]
        windows[ch] = dict(file=SOURCES[source], box=box)
    return result, windows


def outlines():
    result, windows = drawings(ORDER)
    return {' ': dict(path='', advance_width=298)} | result, windows


def extras():
    return drawings(OPTIONS)


# Modest allowances for open corners. Keep the width of the figure settings.
PAIRS = {
    'A': {-72: 'T ’', -54: 'Y T_h', -36: 'V W O C C_h'},
    'F': {-90: '. ,', -62: 'A J Z', -48: 'z -', -30: 'd g q u'},
    'L': {-66: 'T Y', -46: 'T_h ’', -32: 'V W'},
    'P': {-94: '. ,', -55: 'A Z', -36: 'J V I P N X B H L M l z'},
    'T': {-84: '. , J', -66: 'A -', -45: 'Z V z d o u', -32: 'c e g q : ;'},
    'V': {-70: '. ,', -54: 'A Z J - z', -30: 'q d u : ;'},
    'W': {-70: '. , J -', -54: 'd q g e o c : ;', -46: 'A O Q Z s u a t x z s.alt',
          -34: 'e.alt C_o n.alt r m'},
    'Y': {-88: 'J -', -78: 'e d g q o . , : ;', -60: 'a t s c n.alt O Q',
          -42: 'A C C_o G m r e.alt z u w x s.alt'},
    'r': {-46: '. ,'},
    'v': {-58: '. ,'},
    'w': {-56: '. ,'},
    'y': {-64: '. ,'},
}


def positioning(glyph_name):
    def name(key):
        return key if len(key) > 1 else glyph_name(key)

    lines = ['languagesystem DFLT dflt;', 'languagesystem latn dflt;', '',
             'feature dlig {', '  sub C o by C_o;', '  sub C h by C_h;',
             '  sub T h by T_h;', '} dlig;', '',
             'feature ss01 {', '  featureNames { name "Small capital e"; };',
             '  sub e by e.alt;', '} ss01;', '',
             'feature ss02 {', '  featureNames { name "Short n"; };',
             '  sub n by n.alt;', '} ss02;', '',
             'feature ss03 {', '  featureNames { name "Descending s"; };',
             '  sub s by s.alt;', '} ss03;', '']
    if PAIRS:
        lines.append('feature kern {')
        for left, pairs in PAIRS.items():
            for distance, group in pairs.items():
                for right in group.split():
                    lines.append(f'  pos {name(left)} {name(right)} {distance};')
        lines += ['} kern;', '']
    return '\n'.join(lines)


def master(family, output):
    import trace_specimen as trace
    regular, _ = outlines()
    variations, _ = extras()
    trace.assemble(family, regular, ALIASES, output, positioning(trace.glyph_name),
                   METRICS, variations)


if __name__ == '__main__':
    import sys
    from pathlib import Path
    directory = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(directory.parents[1] / 'scripts'))
    master(directory, Path(sys.argv[1]))
