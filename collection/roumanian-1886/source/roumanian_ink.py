"""William F. Capitain’s Roumanian from D17,004.

Top-down coordinates refer to the centres and edges of individual forms.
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



# Native pixel windows on sheet one of the original grant.
WINDOWS = {
    'A': [548, 1538, 655, 1621],
    'B': [740, 1539, 842, 1623],
    'C': [926, 1540, 1027, 1626],
    'D': [1117, 1543, 1222, 1627],
    'E': [1313, 1546, 1408, 1631],
    'F': [1501, 1549, 1590, 1633],
    'G': [1673, 1550, 1780, 1636],
    'H': [551, 1682, 658, 1766],
    'I': [752, 1684, 800, 1768],
    'J': [891, 1686, 974, 1770],
    'K': [1073, 1688, 1172, 1772],
    'L': [1268, 1690, 1360, 1774],
    'M': [1451, 1693, 1581, 1777],
    'N': [1672, 1696, 1777, 1779],
    'O': [545, 1825, 661, 1911],
    'P': [743, 1828, 848, 1911],
    'Q': [926, 1828, 1042, 1915],
    'R': [1123, 1833, 1227, 1917],
    'S': [1313, 1834, 1415, 1921],
    'T': [1493, 1838, 1595, 1922],
    'U': [1673, 1839, 1772, 1925],
    'V': [548, 1971, 646, 2054],
    'W': [721, 1972, 875, 2056],
    'X': [954, 1976, 1069, 2059],
    'Y': [1148, 1978, 1252, 2062],
    'Z': [1328, 1980, 1426, 2064],
    '&': [1507, 1982, 1603, 2068],
    '$': [1681, 1987, 1774, 2075],
    '.': [617, 2165, 652, 2198],
    ',': [725, 2167, 759, 2212],
    ';': [834, 2139, 868, 2213],
    ':': [944, 2141, 979, 2202],
    '-': [1045, 2145, 1091, 2177],
    '’': [1159, 2121, 1193, 2163],
    '!': [1267, 2122, 1309, 2206],
    '?': [1379, 2124, 1449, 2202],
    '1': [614, 2264, 667, 2342],
    '2': [749, 2263, 841, 2343],
    '3': [920, 2264, 1017, 2347],
    '4': [1096, 2269, 1183, 2349],
    '5': [1263, 2270, 1358, 2352],
    '6': [1439, 2271, 1535, 2354],
    '7': [1619, 2275, 1699, 2354],
    '8': [923, 2391, 1022, 2474],
    '9': [1103, 2393, 1202, 2477],
    '0': [1280, 2395, 1389, 2480],
}

def face(data, shade, counters=()):
    core = ink(data)
    core.simplify()
    for hole in counters:
        core = pathops.op(core, ink(hole), pathops.PathOp.DIFFERENCE)
    lines = ink(shade)
    lines.stroke(1.55, pathops.LineCap.ROUND_CAP, pathops.LineJoin.MITER_JOIN, 2.6)
    lines.convertConicsToQuads(.02)
    return pathops.op(core, lines, pathops.PathOp.UNION)


def letters():
    yield 'A', face(
        'M0 60 Q26 31 19 0 H67 Q57 24 86 60 H59 Q62 52 61 40 '
        'Q47 39 43 44 Q39 39 22 40 Q21 51 26 60 Z',
        'M4 66 H34 Q27 55 28 46 Q40 45 44 50 Q47 45 61 46 '
        'M29 36 Q34 22 49 10 M64 66 H94 Q64 28 72 4',
        ['M23 35 Q39 36 43 31 Q48 36 60 35 Q56 17 42 5 Q27 18 23 35 Z'])
    yield 'B', face(
        'M0 0 H54 C71 0 75 13 81 17 Q71 26 63 28 Q75 31 83 44 '
        'Q73 60 56 60 H0 Q20 30 0 0 Z',
        'M4 66 H56 Q77 66 89 46 L74 30 Q82 22 87 19 Q76 6 63 2 '
        'M23 27 Q24 17 27 12 H48 Q56 12 61 16 '
        'M29 54 Q24 44 24 39 H50 Q61 39 63 44',
        ['M17 27 H47 C66 27 66 6 47 6 H23 Q18 16 17 27 Z',
         'M17 33 Q18 44 23 54 H49 C69 54 69 33 49 33 Z'])
    yield 'C', face(
        'M80 0 Q77 9 80 19 C61 1 22 -5 22 30 C22 58 60 68 80 40 V48 '
        'C63 68 26 66 12 46 L0 30 C14 18 17 -3 49 -2 Q70 3 80 0 Z',
        'M40 55 C11 22 45 -4 83 24 Q87 26 86 25 Q83 14 86 6 '
        'M15 50 C34 78 77 69 86 48')
    yield 'D', face(
        'M0 0 H45 C75 0 76 18 87 30 C76 42 75 60 45 60 H0 Q20 30 0 0 Z',
        'M4 66 H45 C78 66 80 43 93 32 C83 25 80 7 58 2 '
        'M29 55 Q18 35 28 12 Q53 10 64 18',
        ['M22 6 Q12 30 22 54 H40 C75 54 75 6 40 6 Z'])
    yield 'E', face(
        'M0 0 H74 Q72 10 76 18 Q67 16 63 6 H22 Q18 15 17 25 '
        'Q37 26 47 19 Q44 29 47 38 Q37 31 17 32 Q17 44 22 54 H63 Q66 45 77 42 '
        'Q73 52 76 60 H0 Q20 30 0 0 Z',
        'M23 26 Q23 19 27 12 H67 Q72 21 82 24 Q78 15 80 4 '
        'M28 55 Q23 42 23 38 Q42 37 53 43 Q50 33 53 24 M4 66 H82 Q79 60 83 47')
    yield 'F', face(
        'M0 0 H70 Q68 10 72 18 Q63 16 59 6 H22 Q18 15 17 25 '
        'Q37 26 47 19 Q44 29 47 38 Q37 31 17 32 Q17 47 27 60 H0 Q20 30 0 0 Z',
        'M23 26 Q23 19 27 12 H63 Q68 21 78 24 Q74 15 76 4 '
        'M4 66 H34 Q23 50 23 38 Q42 37 53 43 Q50 33 53 24')
    yield 'G', face(
        'M83 0 Q78 10 84 21 C50 -4 22 2 22 30 C22 64 81 61 69 34 H89 '
        'Q79 46 88 60 Q79 56 68 59 C21 71 15 43 0 30 '
        'C18 14 19 -9 68 1 Q79 3 83 0 Z',
        'M39 53 C18 30 31 -11 90 27 Q85 16 89 6 M14 46 Q34 75 70 65 '
        'Q83 62 95 67 Q85 52 94 39')
    yield 'H', face(
        'M0 0 H26 Q17 12 17 26 Q38 27 43 21 Q48 27 69 26 Q69 12 60 0 H86 '
        'Q66 30 86 60 H60 Q69 47 69 32 Q48 31 43 37 Q38 31 17 32 Q17 47 26 60 '
        'H0 Q20 30 0 0 Z',
        'M31 4 Q24 14 23 26 M4 66 H33 Q23 52 23 38 Q38 37 44 43 Q49 37 69 38 '
        'M64 66 H93 Q72 33 92 4')
    yield 'I', face('M0 0 H27 Q7 30 27 60 H0 Q20 30 0 0 Z', 'M4 66 H34 Q13 33 33 4')
    yield 'J', face(
        'M0 30 H24 Q18 38 17 47 C20 57 42 57 44 47 Q50 22 37 0 H63 '
        'Q46 25 59 52 Q32 72 10 52 Q9 40 0 30 Z',
        'M29 34 Q23 43 23 54 M18 60 Q37 75 66 55 Q52 27 68 4')
    yield 'K', face(
        'M0 0 H26 Q17 13 17 33 Q63 30 52 0 H79 Q71 4 63 16 L52 28 '
        'Q59 46 80 60 H51 Q55 44 47 32 Q33 39 17 39 Q18 50 26 60 H0 '
        'Q20 30 0 0 Z',
        'M31 4 Q24 14 23 33 M4 66 H33 Q25 54 24 45 Q37 45 51 38 '
        'M54 66 H88 Q68 51 60 30 Q70 21 75 13 Q80 6 84 4')
    yield 'L', face(
        'M0 0 H26 Q9 27 22 54 H56 Q58 45 69 42 Q66 51 69 60 H0 Q20 30 0 0 Z',
        'M31 4 Q16 27 28 55 M4 66 H76 Q72 57 75 47')
    yield 'M', face(
        'M0 0 H42 Q37 17 52 36 Q67 17 62 0 H104 Q84 30 104 60 H77 Q93 39 84 12 '
        'Q56 31 64 60 H40 Q48 31 20 12 Q11 39 27 60 H0 Q20 30 0 0 Z',
        'M4 66 H33 Q15 37 26 16 M44 66 H71 Q63 37 87 21 M81 66 H111 Q90 33 110 4 '
        'M47 4 Q44 17 56 31')
    yield 'N', face(
        'M0 0 H39 Q36 22 66 43 Q71 19 58 0 H84 Q64 30 84 60 H53 '
        'Q54 29 20 10 Q10 37 27 60 H0 Q20 30 0 0 Z',
        'M4 66 H34 Q14 36 26 12 M57 66 H91 Q70 33 90 4 M45 4 Q43 22 67 38')
    oval = ('M0 30 C15 17 15 -2 47 -2 C79 -2 79 17 94 30 '
            'C79 43 79 62 47 62 C15 62 15 43 0 30 Z')
    yield 'O', face(
        oval,
        'M38 56 C13 39 34 -1 67 14 M67 2 Q76 2 87 16 L101 32 '
        'C88 44 84 68 49 68 Q29 68 20 56',
        ['M47 4 C11 4 11 56 47 56 C83 56 83 4 47 4 Z'])
    yield 'P', face(
        'M0 0 H55 C71 0 75 12 82 16 Q71 32 57 32 H17 Q17 46 27 60 H0 Q20 30 0 0 Z',
        'M23 27 Q23 20 27 12 H45 Q59 12 64 16 M4 66 H34 Q25 53 24 38 H59 '
        'Q76 38 90 18 Q76 3 61 1',
        ['M17 27 H48 C68 27 68 6 48 6 H22 Q17 16 17 27 Z'])
    yield 'Q', face(
        'M0 30 C15 17 15 -2 47 -2 C79 -2 79 17 94 30 Q85 40 78 51 Q84 59 93 56 '
        'Q86 67 68 60 Q25 71 11 43 Z',
        'M36 47 C17 25 42 0 71 16 M67 2 Q76 2 87 16 L101 32 Q93 39 80 56 '
        'M24 60 Q35 74 69 66 Q88 74 98 60 M37 55 Q39 51 50 52',
        ['M30 47 Q49 35 70 46 C87 14 51 -6 29 11 C9 29 24 63 58 55 Q50 40 30 47 Z'])
    yield 'R', face(
        'M0 0 H53 C68 0 73 10 82 16 Q69 31 55 33 Q65 49 81 60 H54 Q58 47 50 33 '
        'H17 Q18 47 27 60 H0 Q20 30 0 0 Z',
        'M4 66 H34 Q25 52 23 39 H54 M24 27 Q24 19 27 12 H45 Q58 12 62 16 '
        'M58 66 H90 Q72 49 64 37 Q77 33 89 18 Q76 4 62 2',
        ['M17 27 H47 C65 27 65 6 47 6 H22 Q18 16 17 27 Z'])
    yield 'S', face(
        'M71 0 Q68 7 71 17 C51 4 17 -1 17 13 C17 24 45 18 63 26 '
        'Q70 31 79 44 C52 81 29 54 3 62 Q6 53 3 45 C26 60 59 64 59 47 '
        'C59 30 18 43 5 18 L0 13 Q14 -5 35 -1 Q63 4 71 0 Z',
        'M25 20 C24 7 50 10 78 26 Q74 14 77 6 M8 27 C23 45 47 35 60 46 '
        'M8 68 C27 59 57 88 86 47 Q77 34 64 28')
    yield 'T', face(
        'M0 0 H81 Q79 8 81 16 Q74 15 70 6 H49 Q36 34 54 60 H27 Q45 34 32 6 '
        'H11 Q8 14 0 16 Q2 9 0 0 Z',
        'M5 21 Q12 20 16 12 H35 M31 66 H61 Q42 36 54 12 H74 Q78 19 87 22 '
        'Q85 12 87 5')
    yield 'U', face(
        'M0 0 H26 C-11 78 89 78 53 0 H79 Q61 26 77 52 Q39 75 2 52 Q19 28 0 0 Z',
        'M31 4 Q17 34 37 58 M11 59 Q46 80 84 55 Q67 32 84 5')
    yield 'V', face(
        'M0 3 H20 Q17 24 36 43 Q58 20 52 0 H81 Q45 30 52 60 H21 Q23 24 0 3 Z',
        'M26 6 Q23 23 40 39 M25 66 H60 Q49 37 86 5')
    yield 'W', face(
        'M0 0 H26 Q17 20 40 45 Q65 22 56 0 H76 Q67 22 94 45 Q118 20 109 0 '
        'H136 Q99 30 107 60 H78 Q83 38 66 19 Q48 38 54 60 H25 Q28 27 0 0 Z',
        'M31 4 Q25 20 44 41 M81 4 Q75 20 98 41 M29 66 H62 Q54 49 70 24 '
        'M82 66 H114 Q104 39 141 5')
    yield 'X', face(
        'M0 0 H30 Q24 12 44 26 Q63 13 57 0 H87 L48 30 Q72 49 94 60 H59 '
        'Q65 47 43 34 Q23 49 28 60 H0 Q21 49 39 30 Q18 10 0 0 Z',
        'M36 3 Q33 12 48 23 M4 66 H35 Q28 55 51 38 M63 66 H103 '
        'Q77 52 58 31 L92 5')
    yield 'Y', face(
        'M0 0 H27 Q23 12 42 31 Q60 14 57 0 H84 Q62 14 47 33 Q46 45 55 60 H29 '
        'Q38 45 37 34 Q17 11 0 0 Z',
        'M32 4 Q30 15 46 27 M33 66 H62 Q52 50 53 36 Q73 13 90 6')
    yield 'Z', face(
        'M9 0 H78 Q38 24 31 54 H62 Q67 47 76 46 Q72 54 75 60 H0 '
        'Q38 39 46 6 H21 Q17 13 9 14 Z',
        'M14 19 Q21 18 25 12 H45 M4 66 H82 Q79 58 82 51 M37 54 Q44 27 83 5')
    yield '&', face(
        'M27 23 L16 13 C21 11 27 -1 38 -1 C48 -1 53 10 59 13 Q49 22 38 26 '
        'L49 41 Q55 34 47 28 H72 Q46 44 76 60 H53 L50 56 '
        'C26 73 7 55 0 43 Q9 30 27 23 Z',
        'M36 13 Q36 8 43 8 M31 56 Q16 43 35 32 M15 58 Q33 76 54 62 '
        'M58 66 H86 Q60 48 76 33 M50 29 L63 17 L57 12',
        ['M34 21 C50 15 43 1 36 4 Q27 5 34 21 Z',
         'M30 27 C1 45 28 65 47 51 Z'])
    yield '$', face(
        'M26 -4 H32 V-1 H39 V-4 H45 V-1 Q63 0 66 16 H52 Q55 8 45 5 V24 '
        'Q62 25 73 41 Q61 58 45 59 V65 H39 V60 H32 V65 H26 V60 Q8 56 0 36 H20 '
        'Q14 51 26 53 V28 Q8 26 0 14 Q11 0 26 -1 Z',
        'M4 22 Q10 30 26 34 M13 56 Q20 64 32 66 V71 H51 V65 Q69 61 79 43 L63 29 '
        'M54 22 H73 Q70 10 59 5 M51 51 V41 L55 41 M22 16 V12 L26 11',
        ['M15 15 Q15 6 26 5 V23 Q15 22 15 15 Z', 'M32 5 H39 V24 H32 Z',
         'M32 29 H39 V54 H32 Z', 'M45 31 V54 C59 53 60 33 45 31 Z'])
    yield '1', face(
        'M0 16 Q12 10 12 2 H31 Q13 31 31 58 H6 Q18 44 14 16 Z',
        'M5 22 Q9 22 15 20 M10 64 H38 Q19 34 36 7')
    yield '2', face(
        'M0 23 C7 7 14 0 37 0 Q60 -1 72 17 C58 41 18 35 17 49 Q61 52 69 42 '
        'Q67 52 69 59 H3 C10 27 54 36 54 18 C54 2 8 -1 19 23 Z',
        'M4 29 H26 C19 20 28 6 55 14 M31 46 Q66 40 78 19 L63 4 '
        'M9 65 H76 Q73 54 75 47')
    yield '3', face(
        'M1 21 Q12 -1 35 -1 Q60 -1 73 15 L57 29 L74 45 Q61 62 35 62 '
        'Q8 62 0 39 H21 C5 64 55 60 55 43 Q55 32 38 32 V27 Q54 27 54 16 '
        'C54 1 9 0 21 21 Z',
        'M5 27 H29 C18 14 38 7 56 16 M57 4 L80 17 L68 29 L82 46 Q62 77 16 64 '
        'M44 38 Q51 38 56 42 M26 44 Q22 48 26 53')
    yield '4', face(
        'M0 40 L38 2 H64 Q53 20 54 40 H68 V46 H55 Q56 51 60 59 H35 L39 46 H0 Z',
        'M5 52 H37 M42 65 H69 L62 52 H74 V46 M69 8 Q58 25 60 41 M18 40 L42 15',
        ['M9 40 H42 Q48 24 40 8 Z'])
    yield '5', face(
        'M12 1 H60 L69 -1 L64 12 H16 L14 22 Q54 7 75 40 Q68 61 37 61 '
        'Q9 61 0 36 H22 C7 60 57 61 57 40 C57 24 30 18 9 30 L6 28 Z',
        'M22 18 H69 L75 4 M14 36 Q35 20 55 34 M26 41 Q23 45 27 54 '
        'M64 23 Q72 23 81 42 Q65 77 15 61')
    yield '6', face(
        'M0 29 Q10 -1 40 -1 Q65 -1 73 20 H55 C59 4 22 -1 18 26 Q54 10 76 43 '
        'Q64 62 36 62 Q10 62 0 29 Z',
        'M27 21 Q29 8 55 13 M66 7 L79 26 H66 L83 44 Q65 78 19 63 '
        'M28 53 Q18 31 58 36',
        ['M18 33 C19 65 59 61 59 43 C59 28 35 20 18 33 Z'])
    yield '7', face(
        'M0 2 H64 Q36 32 42 59 H13 Q42 33 42 13 Q14 9 0 18 Z',
        'M5 23 Q14 15 42 19 M17 65 H50 Q37 38 69 7')
    yield '8', face(
        'M3 15 Q15 -1 40 -1 Q66 -1 77 15 L60 29 L78 44 Q65 62 39 62 '
        'Q11 62 0 44 L18 29 Z',
        'M26 20 Q28 9 58 13 M66 4 L84 17 L69 30 L85 46 Q64 76 12 60 '
        'M24 52 Q18 33 60 39',
        ['M20 16 C20 1 58 2 58 15 C58 30 20 30 20 16 Z',
         'M17 44 C17 28 61 28 61 44 C61 60 17 60 17 44 Z'])
    yield '9', face(
        'M0 21 Q14 -1 40 -1 Q62 -1 78 31 Q67 62 38 62 Q10 62 0 41 H21 '
        'C7 57 53 67 58 31 Q18 50 0 21 Z',
        'M24 29 Q19 4 57 16 M59 5 L85 33 Q70 79 15 61 M25 53 C20 36 38 52 57 39',
        ['M57 24 C54 -2 17 0 17 20 Q17 45 57 24 Z'])
    yield '0', face(
        'M0 30 Q20 -2 43 -2 Q68 -2 88 30 Q68 62 43 62 Q20 62 0 30 Z',
        'M35 56 C11 38 26 -3 62 15 M62 4 Q76 6 95 32 Q57 88 15 56',
        ['M19 30 C19 -4 69 -4 69 30 C69 65 19 65 19 30 Z'])
    dot = 'M0 50 H14 Q11 55 14 60 H0 Q3 55 0 50 Z '
    ds = 'M4 66 H21 Q18 60 20 55 '
    upper = 'M0 19 H14 Q11 24 14 29 H0 Q3 24 0 19 Z '
    us = 'M4 35 H21 Q18 29 20 24 '
    comma = 'M0 50 H14 C8 59 22 69 0 72 L0 70 Q9 68 7 60 H0 Q3 55 0 50 Z '
    cs = 'M4 65 H8 M5 78 Q23 77 20 63 Q19 58 20 55 '
    yield '.', face(dot, ds)
    yield ',', face(comma, cs)
    yield ':', face(upper + dot, us + ds)
    yield ';', face(upper + comma, us + cs)
    yield '-', face(
        'M0 37 L5 26 Q18 30 28 25 L23 37 Q11 32 0 37 Z',
        'M5 42 Q15 38 28 43 L33 31')
    yield '’', face(
        'M0 0 H14 C8 9 22 19 0 22 L0 20 Q9 18 7 10 H0 Q3 5 0 0 Z',
        'M4 15 H8 M5 28 Q23 27 20 13 Q19 8 20 5')
    yield '!', face(
        'M0 0 H24 Q10 18 17 44 H7 Q14 18 0 0 Z M4 50 H20 Q16 55 20 60 H4 Q8 55 4 50 Z',
        'M23 45 Q16 22 29 5 M8 66 H27 Q23 60 26 55')
    yield '?', face(
        'M0 12 Q12 -1 23 -1 Q36 -1 48 12 C42 28 20 29 20 39 L27 41 Q19 54 12 39 '
        'C12 29 31 28 31 14 C31 0 8 4 16 21 Q10 21 0 12 Z '
        'M14 50 H28 Q25 55 28 60 H14 Q17 55 14 50 Z',
        'M10 24 Q18 29 22 26 Q18 10 32 13 M26 41 Q26 38 34 35 Q49 27 55 14 L45 5 '
        'M18 66 H35 Q32 60 34 55')


SHEET = 'reference/us-design-patent-D17004-native-sheet-1.png'
METRICS = dict(cap_height=660, x_height=660, ascent=850, descent=-230,
               win_ascent=850, win_descent=230, line_gap=50)
ALIASES = {c.lower(): c for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'} | {"'": '’'}


def outlines():
    result = {' ': dict(path='', advance_width=405)}
    windows = {}
    for ch, shape in letters():
        left, _, right, _ = shape.bounds
        pad = (19 if ch in 'COQSG' else 36 if ch in '$!1’.,:;-' else
               24 if ch in 'ADJTVWXY02356789' else 28)
        pen = SVGPathPen(None)
        shape.draw(TransformPen(ExtremaPen(pen), (11, 0, 0, -11, pad-11*left, 660)))
        result[ch] = dict(path=pen.getCommands(), advance_width=round(11*(right-left))+2*pad,
                          preserve_coordinates=True, preserve_commands=True)
        windows[ch] = dict(file=SHEET, box=WINDOWS[ch])
    return result, windows


def positioning(glyph_name):
    text = ['languagesystem DFLT dflt;', 'languagesystem latn dflt;', '',
            'feature kern {']
    pairs = [
        ('AT TA AY YA', -91), ('AV VA AW WA', -110), ('AJ', -16),
        ('LA', -14), ('LT LV LW LY', -77), ('FA PA', -57),
        ('AC AG AO AQ CA GA OA QA SA', -25), ('TC TG TO TQ', -30),
        ('VC VG VO VQ WC WG WO WQ YC YG YO YQ', -44),
        ('OV OW OY XV GO', -17), ('OC OO OG', -12),
        ('A’ L’ T. T, V. V, W. W, Y. Y, F. F, P. P,', -88),
    ]
    for group, distance in pairs:
        for a, b in group.split():
            text.append(f'  pos {glyph_name(a)} {glyph_name(b)} {distance};')
    text.extend(['} kern;', ''])
    return '\n'.join(text)


def master(family, output):
    import trace_specimen as trace
    drawings, _ = outlines()
    trace.assemble(family, drawings, ALIASES, output, positioning(trace.glyph_name), METRICS)


if __name__ == '__main__':
    import sys
    from pathlib import Path
    directory = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(directory.parents[1] / 'scripts'))
    master(directory, Path(sys.argv[1]))
