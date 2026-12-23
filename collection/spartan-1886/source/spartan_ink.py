"""William F. Capitain’s Spartan from D17,013.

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
    'A': [593, 1195, 748, 1344],
    'B': [817, 1193, 956, 1343],
    'C': [1024, 1189, 1162, 1344],
    'D': [1236, 1191, 1388, 1341],
    'E': [1459, 1192, 1599, 1341],
    'F': [1673, 1192, 1811, 1341],
    'G': [592, 1404, 742, 1558],
    'H': [818, 1405, 971, 1555],
    'I': [1048, 1404, 1129, 1554],
    'J': [1218, 1404, 1334, 1557],
    'K': [1429, 1404, 1583, 1554],
    'L': [1676, 1403, 1813, 1554],
    'M': [594, 1619, 771, 1771],
    'N': [833, 1617, 988, 1770],
    'O': [1049, 1613, 1201, 1768],
    'P': [1264, 1616, 1402, 1766],
    'Q': [1457, 1614, 1611, 1779],
    'R': [1667, 1616, 1816, 1765],
    'S': [596, 1827, 726, 1983],
    'T': [833, 1828, 969, 1979],
    'U': [1078, 1827, 1224, 1979],
    'V': [1333, 1828, 1491, 1978],
    'W': [1595, 1826, 1819, 1978],
    'X': [689, 2042, 850, 2190],
    'Y': [923, 2040, 1082, 2188],
    'Z': [1161, 2041, 1299, 2188],
    '&': [1379, 2041, 1529, 2189],
    '$': [1607, 2032, 1729, 2204],
    '1': [599, 2251, 679, 2402],
    '2': [755, 2249, 868, 2403],
    '3': [941, 2248, 1051, 2402],
    '4': [1128, 2249, 1255, 2400],
    '5': [1332, 2250, 1443, 2401],
    '6': [1511, 2248, 1639, 2402],
    '7': [1709, 2247, 1820, 2402],
    '8': [599, 2461, 713, 2614],
    '9': [773, 2461, 898, 2614],
    '0': [956, 2459, 1097, 2611],
    '.': [1162, 2562, 1212, 2611],
    ',': [1250, 2565, 1300, 2626],
    ':': [1343, 2508, 1396, 2612],
    ';': [1439, 2511, 1490, 2627],
    '-': [1528, 2514, 1588, 2560],
    '!': [1626, 2462, 1686, 2612],
    '?': [1728, 2464, 1824, 2612],
}

def expand(silhouette, radius, corner=pathops.LineJoin.MITER_JOIN):
    edge = pathops.Path()
    edge.addPath(silhouette)
    edge.stroke(2*radius, pathops.LineCap.ROUND_CAP, corner, 2.45)
    edge.convertConicsToQuads(.02)
    return pathops.op(silhouette, edge, pathops.PathOp.UNION)


def face(data, counters=(), pointed=False):
    core = ink(data)
    core.simplify()
    for hole in counters:
        core = pathops.op(core, ink(hole), pathops.PathOp.DIFFERENCE)
    # Both the outer edge and interior whites carry the outline.
    inner = expand(core, 3.35)
    # Keep a full gap at the few acute points where a bevel would pinch.
    if pointed:
        rounded = expand(core, 3.35, pathops.LineJoin.ROUND_JOIN)
        inner = pathops.op(inner, rounded, pathops.PathOp.UNION)
    outer = expand(inner, 2.9, pathops.LineJoin.ROUND_JOIN)
    band = pathops.op(outer, inner, pathops.PathOp.DIFFERENCE)
    return pathops.op(core, band, pathops.PathOp.UNION)


# The side bead lies just above the centre line.
LEFT = ('L0 120 V118.5 Q16 116 16 100 V70 '
        'C0 68 0 48 16 46 V20 Q16 4 0 1.5 V0 ')
RIGHT = ('V1.5 Q34 4 34 20 V46 C50 48 50 68 34 70 V100 Q34 116 50 118.5 V120 ')
IBAR = 'M0 0 H50 ' + RIGHT + LEFT + 'Z'


def letters():
    yield 'A', face(
        'M39 0 H88 V1.5 Q70 3 74 16 L84 45 C103 42 109 62 93 68 '
        'L104 99 Q110 116 126 118.5 V120 H74 V118.5 Q93 116 87 99 '
        'L82 82 H31 L26 99 Q22 116 42 118.5 V120 H0 V118.5 Q16 116 22 99 '
        'L32 69 C18 63 21 44 39 46 L50 16 Q54 3 39 1.5 Z',
        ['M32 78 H81 L54 11 Z'])
    yield 'B', face(
        'M0 0 H66 C118 0 119 46 78 57 C126 70 110 120 66 120 ' + LEFT + 'Z',
        ['M34 2 H63 C98 2 98 56 63 56 H34 Z',
         'M34 58 H63 C100 58 100 118 63 118 H34 Z'])
    yield 'C', face(
        'M109 3 Q100 22 109 42 Q95 43 87 31 '
        'C104 15 84 -2 65 -2 C39 -2 36 28 36 60 C36 96 42 122 71 122 '
        'C107 122 117 66 86 66 C64 66 73 93 86 85 C86 102 60 98 60 82 '
        'C60 56 109 54 109 87 C109 112 89 124 68 124 Q26 124 13 70 '
        'C-4 69 -4 47 13 46 Q24 -4 65 -4 Q79 -4 94 5 Q100 11 109 3 Z', pointed=True)
    yield 'D', face(
        'M0 0 H50 C76 0 102 21 107 46 C124 47 124 69 107 70 '
        'C103 96 77 120 50 120 ' + LEFT + 'Z',
        ['M34 2 H49 C108 2 108 118 49 118 H34 Z'])
    yield 'E', face(
        'M0 0 H108 Q101 20 109 40 Q95 41 84 30 '
        'C99 16 86 2 75 2 H34 V56 C49 56 58 54 61 39 L63 40 V76 L61 77 '
        'Q58 58 34 58 V118 H76 C91 118 99 99 85 88 Q94 73 109 75 '
        'Q101 96 110 120 ' + LEFT + 'Z')
    yield 'F', face(
        'M0 0 H108 Q101 22 109 43 Q95 44 84 31 C99 16 86 2 75 2 H36 V56 '
        'C51 56 60 54 63 38 L65 39 V78 L63 79 Q60 58 36 58 V100 '
        'Q36 116 52 118.5 V120 ' + LEFT + 'Z')
    yield 'G', face(
        'M106 2 Q96 21 108 42 Q94 43 82 31 '
        'C99 15 84 -2 65 -2 C39 -2 33 28 33 60 C33 96 39 122 60 122 '
        'C93 122 93 73 72 71 V69 H121 V71 C101 73 99 102 110 120 '
        'L109 121 Q99 108 87 115 C55 136 20 117 13 70 C-4 69 -4 47 13 46 '
        'Q24 -4 65 -4 Q79 -4 94 5 Q99 10 106 2 Z', pointed=True)
    yield 'H', face(
        'M0 0 H50 V1.5 Q34 4 34 20 V56 H88 V20 Q88 4 72 1.5 V0 H122 '
        'V1.5 Q106 4 106 20 V46 C122 48 122 68 106 70 V100 Q106 116 122 118.5 '
        'V120 H72 V118.5 Q88 116 88 100 V58 H34 V100 Q34 116 50 118.5 V120 ' + LEFT + 'Z')
    yield 'I', face(IBAR)
    yield 'J', face(
        'M36 0 H86 V1.5 Q70 4 70 20 V46 C86 48 86 68 70 70 V89 '
        'Q70 101 74 108 C58 125 14 134 2 107 C-9 82 30 72 30 95 '
        'Q30 112 11 104 C8 118 52 137 52 101 V70 C36 68 36 48 52 46 '
        'V20 Q52 4 36 1.5 Z')
    yield 'K', face(
        'M0 0 H50 V1.5 Q34 4 34 20 V74 L53 56 L49 48 Q55 50 61 50 '
        'L83 24 Q98 4 75 1.5 V0 H119 V1.5 Q102 3 90 18 L62 51 '
        'Q74 54 83 53 Q77 57 81 66 L104 101 Q115 118 125 118.5 V120 '
        'H71 V118.5 Q88 115 79 99 L54 58 L34 77 V100 Q34 116 50 118.5 V120 ' + LEFT + 'Z', pointed=True)
    yield 'L', face(
        'M0 0 H50 V1.5 Q34 4 34 20 V46 C50 48 50 68 34 70 V118 H72 '
        'C92 118 90 96 80 87 Q86 73 106 73 Q93 91 105 120 H0 ' + LEFT + 'Z')
    yield 'M', face(
        'M0 0 H34 L74 95 L114 0 H148 V1.5 Q132 4 132 20 V46 '
        'C148 48 148 68 132 70 V100 Q132 116 148 118.5 V120 H98 V118.5 '
        'Q114 116 114 100 V7 L75 98 L79 109 L64 120 L19 9 V98 Q19 115 37 118.5 '
        'V120 H0 V118.5 Q17 115 17 98 V70 C1 68 1 48 17 46 V22 Q17 4 0 1.5 Z')
    yield 'N', face(
        'M0 0 H30 L105 91 V22 Q105 4 88 1.5 V0 H124 V1.5 Q107 4 107 22 '
        'V46 C123 48 123 68 107 70 V93 L115 103 L106 119 L20 15 V98 '
        'Q20 115 37 118.5 V120 H1 V118.5 Q18 115 18 98 V70 C2 68 2 48 18 46 '
        'V22 Q18 4 0 1.5 Z')
    oval = ('M62 -3 Q101 -3 111 46 C128 47 128 69 111 70 Q104 123 62 123 '
            'Q20 123 13 70 C-4 69 -4 47 13 46 Q23 -3 62 -3 Z')
    hole = ('M62 -1 C39 -1 31 17 31 60 C31 103 39 121 62 121 '
            'C85 121 93 103 93 60 C93 17 85 -1 62 -1 Z')
    yield 'O', face(oval, [hole])
    yield 'P', face(
        'M0 0 H64 C124 0 124 63 64 63 H34 V100 Q34 116 50 118.5 V120 ' + LEFT + 'Z',
        ['M34 2 H64 C100 2 100 61 64 61 H34 Z'])
    yield 'Q', face(
        'M62 0 Q101 0 111 49 C128 50 128 72 111 73 Q109 95 98 108 '
        'Q111 124 124 108 L125 109 L95 134 L87 121 C46 141 18 108 13 73 '
        'C-4 72 -4 50 13 49 Q23 0 62 0 Z',
        ['M37 107 Q59 92 90 106 Q93 86 93 61 C93 19 85 2 62 2 '
         'C39 2 31 19 31 61 Q31 94 37 107 Z',
         'M38 109 Q60 94 84 118 Q61 133 38 109 Z'])
    yield 'R', face(
        'M0 0 H64 C124 0 132 46 74 59 L101 101 Q112 117 120 118.5 V120 '
        'H89 L51 59 H34 V100 Q34 116 50 118.5 V120 ' + LEFT + 'Z',
        ['M34 2 H64 C103 2 99 51 73 57 L67 46 L51 57 H34 Z'])
    yield 'S', face(
        'M78 31 C101 7 51 -11 29 7 C8 24 26 43 49 46 '
        'C74 51 100 54 100 88 C100 120 58 137 16 112 L1 119 '
        'Q11 96 1 72 Q17 70 26 87 C4 102 38 131 68 117 '
        'C98 104 96 74 62 70 C28 66 3 61 3 28 C3 0 51 -14 81 1 '
        'Q87 5 91 6 L99 0 Q91 21 98 43 Q88 43 78 31 Z', pointed=True)
    yield 'T', face(
        'M0 0 H104 Q96 22 104 44 Q92 45 81 32 C96 21 84 2 70 2 H61 V46 '
        'C77 48 77 68 61 70 V100 Q61 116 77 118.5 V120 H27 V118.5 '
        'Q43 116 43 100 V70 C27 68 27 48 43 46 V2 H35 C21 2 9 21 24 32 '
        'Q13 45 0 44 Q8 22 0 0 Z')
    yield 'U', face(
        'M0 0 H50 V1.5 Q34 4 34 20 V95 C34 128 96 128 96 95 V20 '
        'Q96 4 80 1.5 V0 H116 V1.5 Q98 4 98 20 V46 C114 48 114 68 98 70 '
        'V95 Q98 102 103 106 C83 125 56 132 11 106 Q16 102 16 95 '
        'V70 C0 68 0 48 16 46 V20 Q16 4 0 1.5 Z')
    yield 'V', face(
        'M0 0 H58 V1.5 Q37 4 45 26 L73 105 L103 24 Q109 5 89 1.5 V0 H129 '
        'V1.5 Q114 3 107 20 L97 46 C110 49 103 72 88 70 L75 107 '
        'Q76 117 89 118.5 V120 H41 V118.5 Q59 116 52 98 L42 70 '
        'C26 73 16 53 33 46 L24 21 Q18 3 0 1.5 Z')
    yield 'W', face(
        'M0 0 H55 V1.5 Q34 3 42 24 L72 106 L97 39 L90 21 Q83 3 70 1.5 V0 '
        'H124 V1.5 Q103 4 111 25 L139 105 L169 24 Q176 4 155 1.5 V0 H195 '
        'V1.5 Q180 3 173 20 L163 46 C176 49 169 72 154 70 L141 107 '
        'Q142 117 155 118.5 V120 H107 V118.5 Q125 116 118 98 L98 42 L73 109 '
        'Q76 117 90 118.5 V120 H41 V118.5 Q58 116 51 98 L40 70 '
        'C22 73 14 53 31 46 L22 21 Q16 3 0 1.5 Z')
    yield 'X', face(
        'M7 0 H59 V1.5 C31 3 55 27 69 47 L92 19 Q102 5 87 1.5 V0 H125 V1.5 '
        'C103 3 93 21 71 48 C86 42 95 62 85 69 L108 102 Q120 117 132 118.5 '
        'V120 H76 V118.5 Q96 116 86 101 L63 68 L57 68 L31 99 Q21 114 43 118.5 '
        'V120 H0 V118.5 C22 115 40 85 54 68 C42 64 39 52 49 46 '
        'L32 21 Q19 3 7 1.5 Z')
    yield 'Y', face(
        'M0 0 H59 V1.5 C32 4 53 25 71 53 L94 19 Q105 4 86 1.5 V0 H130 '
        'V1.5 C109 3 95 21 84 46 C98 55 88 69 74 69 V100 Q74 116 90 118.5 '
        'V120 H40 V118.5 Q56 116 56 100 V69 C42 68 34 56 45 46 L26 20 '
        'Q14 4 0 1.5 Z')
    yield 'Z', face(
        'M14 0 H107 L31 118 H63 C83 118 86 98 76 89 Q83 73 101 76 Q93 98 103 120 '
        'H0 L77 2 H51 C29 2 22 19 32 29 Q26 42 12 41 Q18 22 14 0 Z')
    yield '&', face(
        'M38 43 Q30 26 21 17 C37 11 40 -4 55 -4 C70 -4 70 7 81 16 Q68 34 52 40 '
        'L78 76 C88 60 104 33 118 57 Q112 68 105 68 C104 50 91 60 80 78 '
        'Q109 122 119 108 L121 110 C110 126 90 119 79 107 '
        'C42 149 -49 89 38 43 Z',
        ['M51 38 C72 30 64 0 53 0 Q29 0 51 38 Z',
         'M39 46 C-20 71 60 139 77 104 Q61 83 39 45 Z'])
    yield '$', face(
        'M38 -11 H43 V-3 H51 V-11 H55 V-3 C77 -3 91 20 81 40 Q67 38 66 26 '
        'C80 25 76 6 55 1 V50 C104 57 107 110 55 122 V133 H51 V123 H43 V133 '
        'H38 V123 C12 121 -9 97 4 73 Q18 71 24 88 C5 89 4 116 38 120 V63 '
        'C-13 54 -12 3 38 -3 Z',
        ['M38 1 C7 4 -1 39 38 47 Z','M43 0 H51 V49 L43 48 Z',
         'M43 64 L51 66 V120 H43 Z','M55 67 V119 C92 112 91 74 55 67 Z'])
    yield '1', face(
        'M0 12 Q28 13 32 0 H34 V46 C50 48 50 68 34 70 V100 Q34 116 50 118.5 '
        'V120 H0 V118.5 Q16 116 16 100 V70 C0 68 0 48 16 46 V21 Q16 14 0 14 Z')
    yield '2', face(
        'M0 120 C0 76 66 79 66 34 C66 10 56 0 40 0 C19 0 5 12 11 23 Q12 32 25 33 Q28 51 10 54 '
        'Q3 45 3 37 C3 15 19 -2 40 -2 C66 -2 85 10 85 34 C85 80 31 72 10 99 '
        'C39 88 78 129 83 87 L85 87 C84 136 49 125 28 108 Q14 98 6 106 '
        'Q1 111 4 121 Q0 125 0 120 Z')
    yield '3', face(
        'M12 44 C-11 12 30 -11 60 1 C86 12 84 45 57 56 C94 70 90 116 48 122 '
        'C10 127 -11 102 5 72 Q24 75 24 92 C6 90 4 111 27 118 '
        'C54 127 63 109 63 84 C63 66 53 57 42 57 Q32 60 31 57 Q31 53 42 55 '
        'C57 55 61 44 61 30 C61 -12 18 -2 15 11 Q10 21 23 23 Q27 39 12 44 Z')
    yield '4', face(
        'M38 0 H57 C54 40 28 74 10 88 H59 V38 Q72 39 75 29 H77 V88 '
        'Q96 87 98 76 H100 V100 H98 Q96 89 77 90 V100 Q77 116 93 118.5 V120 '
        'H43 V118.5 Q59 116 59 100 V90 H7 Q1 98 0 95 Q-1 91 8 88 '
        'C32 71 48 42 38 0 Z')
    yield '5', face(
        'M14 0 C33 3 65 10 81 -2 L82 -1 Q67 22 16 17 V47 '
        'C40 27 81 46 81 81 C81 135 0 134 0 90 Q0 79 9 69 Q23 70 24 86 '
        'C0 90 10 119 36 119 C57 119 63 108 63 79 C63 30 21 36 8 59 L6 58 '
        'Q14 48 14 31 Z')
    yield '6', face(
        'M31 58 C61 25 98 48 98 82 C98 132 19 143 13 70 C-4 69 -4 47 13 46 '
        'C21 -21 114 -12 90 40 Q73 39 73 23 C96 20 72 -10 48 4 Q31 13 31 58 Z',
        ['M31 61 C30 104 34 119 55 119 Q79 119 79 83 C79 44 56 33 31 61 Z'])
    yield '7', face(
        'M0 0 H2 Q4 16 11 8 C40 -20 84 50 81 3 C86 -6 92 9 76 22 '
        'C31 58 21 103 52 104 Q52 118 34 123 C34 107 -11 88 73 24 '
        'C44 32 5 -6 2 36 H0 Z')
    yield '8', face(
        'M30 55 C-12 41 0 -2 43 -2 C88 -2 99 41 56 55 C100 68 97 122 43 122 '
        'C-10 122 -14 68 30 55 Z',
        ['M43 54 C62 54 65 45 65 25 Q65 0 43 0 Q21 0 21 25 C21 45 24 54 43 54 Z',
         'M43 120 C64 120 66 111 66 87 Q66 56 43 56 Q20 56 20 87 C20 111 22 120 43 120 Z'])
    yield '9', face(
        'M65 64 C35 94 0 74 0 40 C0 -14 74 -22 83 46 C100 47 100 69 83 70 '
        'C75 141 -15 131 7 80 Q23 81 24 96 C0 100 25 130 49 117 Q65 108 65 64 Z',
        ['M65 61 C66 18 62 0 41 0 Q18 0 18 40 C18 79 42 86 65 61 Z'])
    yield '0', face(
        'M56 -2 Q87 -2 97 46 C114 47 114 69 97 70 Q90 122 56 122 '
        'Q20 122 13 70 C-4 69 -4 47 13 46 Q23 -2 56 -2 Z',
        ['M56 0 C37 0 31 17 31 60 C31 103 37 120 56 120 '
         'C74 120 79 103 79 60 C79 17 74 0 56 0 Z'])
    stop = 'M0 109 A11 11 0 1 0 22 109 A11 11 0 1 0 0 109 Z '
    head = 'M0 56 A11 11 0 1 0 22 56 A11 11 0 1 0 0 56 Z '
    comma = 'M17 116 C0 127 -7 100 10 98 C25 96 29 124 6 131 L5 129 Q18 123 17 116 Z '
    yield '.', face(stop)
    yield ',', face(comma)
    yield ':', face(head + stop)
    yield ';', face(head + comma)
    yield '-', face('M8 52 H24 C36 52 36 68 24 68 H8 C-3 68 -3 52 8 52 Z')
    yield '!', face(
        'M0 0 H31 V1.5 Q16 12 16.5 82 H14.5 Q15 12 0 1.5 Z '
        'M4.5 109 A11 11 0 1 0 26.5 109 A11 11 0 1 0 4.5 109 Z')
    yield '?', face(
        'M5 45 C-15 6 27 -10 54 5 C70 13 72 39 53 53 C38 64 26 68 32 83 '
        'Q25 85 30 71 C34 60 50 55 50 30 Q50 2 31 2 C7 2 2 24 19 27 Q19 40 5 45 Z '
        'M22 109 A11 11 0 1 0 44 109 A11 11 0 1 0 22 109 Z')


SHEET = 'reference/us-design-patent-D17013-native-sheet-1.png'
METRICS = dict(cap_height=728, x_height=728, ascent=855, descent=-195,
               win_ascent=855, win_descent=195, line_gap=50)
ALIASES = {c.lower(): c for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'}


def outlines():
    result = {' ': dict(path='', advance_width=325)}
    windows = {}
    for ch, shape in letters():
        left, _, right, _ = shape.bounds
        pad = (22 if ch in 'COQSG' else 37 if ch in '$!1.,:;-' else
               25 if ch in 'ADJTVWXY02356789' else 29)
        pen = SVGPathPen(None)
        shape.draw(TransformPen(ExtremaPen(pen), (5.5, 0, 0, -5.5, pad-5.5*left, 694)))
        result[ch] = dict(path=pen.getCommands(), advance_width=round(5.5*(right-left))+2*pad,
                          preserve_coordinates=True, preserve_commands=True)
        windows[ch] = dict(file=SHEET, box=WINDOWS[ch])
    return result, windows


def positioning(glyph_name):
    text = ['languagesystem DFLT dflt;', 'languagesystem latn dflt;', '',
            'feature kern {']
    pairs = [
        ('AT TA YA', -87), ('AV VA AW WA', -95), ('AY', -81),
        ('LT LV LW LY', -65), ('FA PA', -46), ('LA', -16),
        ('AC AG AO AQ CA GA OA SA', -39), ('QA', -33), ('TC TG TO TQ', -35),
        ('VC VG VO VQ WC WG WO WQ YC YG YO YQ', -64),
        ('OV OW OY XV', -40),
        ('T. T, V. V, W. W, Y. Y, F. F, P. P,', -90),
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
