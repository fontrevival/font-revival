"""William F. Capitain’s Utopian, D17,629.

Top-down pen coordinates use a capital body of 100 and a lowercase baseline at 77.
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



SHEET = "reference/us-design-patent-D17629-native-sheet-1.png"
CHICAGO = "reference/marder-luse-1889-hathi-059.png"
# Native pixel windows on sheet one of the original grant.
WINDOWS = {
    'A': [614, 881, 743, 995],
    'A.long': [763, 883, 899, 996],
    'B': [927, 887, 1013, 999],
    'C': [1047, 886, 1148, 1003],
    'D': [1183, 890, 1287, 1003],
    'E': [1321, 891, 1421, 1005],
    'F': [1455, 894, 1556, 1005],
    'G': [1591, 898, 1688, 1010],
    'H': [1720, 899, 1844, 1014],
    'I': [628, 1051, 668, 1163],
    'J': [715, 1054, 780, 1168],
    'K': [835, 1055, 962, 1168],
    'L': [1011, 1059, 1105, 1169],
    'M': [1155, 1060, 1263, 1173],
    'N': [1320, 1061, 1415, 1174],
    'O': [1470, 1065, 1556, 1177],
    'P': [1609, 1068, 1696, 1180],
    'Q': [1744, 1070, 1829, 1185],
    'R': [622, 1229, 718, 1340],
    'R.long': [753, 1231, 878, 1344],
    'S': [915, 1232, 1006, 1346],
    'T': [1045, 1234, 1156, 1347],
    'U': [1201, 1236, 1290, 1349],
    'V': [1329, 1238, 1451, 1350],
    'W': [1486, 1243, 1632, 1353],
    'W.long': [1665, 1246, 1841, 1357],
    'X': [615, 1398, 714, 1512],
    'Y': [763, 1400, 890, 1514],
    'Z': [934, 1403, 1013, 1516],
    '&': [1062, 1407, 1152, 1516],
    'a_n_d': [1202, 1409, 1308, 1518],
    'C_h': [1358, 1407, 1449, 1522],
    'T_h': [1497, 1413, 1634, 1526],
    '$': [706, 1568, 769, 1665],
    '1': [813, 1573, 852, 1661],
    '2': [897, 1575, 959, 1663],
    '3': [995, 1575, 1055, 1686],
    '4': [1085, 1578, 1160, 1665],
    '5': [1194, 1577, 1248, 1688],
    '6': [1288, 1580, 1349, 1673],
    '7': [1385, 1581, 1449, 1693],
    '8': [1482, 1584, 1543, 1673],
    '9': [1579, 1586, 1642, 1674],
    '0': [1678, 1588, 1740, 1676],
    'a': [610, 1761, 659, 1831],
    'b': [696, 1741, 744, 1830],
    'c': [776, 1765, 815, 1831],
    'd': [848, 1745, 896, 1833],
    'e': [934, 1768, 977, 1837],
    'f': [1010, 1747, 1049, 1833],
    'g': [1072, 1759, 1127, 1859],
    'h': [1159, 1748, 1211, 1859],
    'i': [1246, 1749, 1277, 1837],
    'j': [1315, 1750, 1347, 1862],
    'k': [1384, 1753, 1440, 1839],
    'l': [1482, 1754, 1509, 1841],
    'm': [1555, 1778, 1633, 1843],
    'n': [1684, 1780, 1737, 1845],
    'o': [1780, 1783, 1827, 1848],
    'p': [724, 1923, 776, 2011],
    'q': [809, 1925, 860, 2011],
    'r': [894, 1927, 942, 1991],
    's': [972, 1928, 1016, 1994],
    's.alt': [1050, 1928, 1091, 2015],
    't': [1120, 1917, 1160, 1994],
    'u': [1192, 1931, 1247, 1996],
    'v': [1282, 1931, 1333, 1997],
    'w': [1368, 1934, 1444, 2000],
    'x': [1477, 1936, 1535, 2001],
    'y': [1570, 1923, 1622, 2025],
    'z': [1657, 1940, 1706, 2003],
    '.': [972, 2107, 993, 2129],
    ',': [1027, 2109, 1046, 2142],
    ':': [1084, 2070, 1106, 2130],
    ';': [1144, 2071, 1167, 2137],
    '-': [1196, 2085, 1238, 2110],
    '’': [1268, 2044, 1289, 2069],
    '!': [1328, 2046, 1351, 2133],
    '?': [1383, 2046, 1433, 2135],
}
# Other styles in BANK, Clubs and SEATING on printed page 53.
OTHER = {
    'A.plain': [1304, 2920, 1515, 3159],
    'C.alt': [3575, 5421, 3835, 5832],
    'T.plain': [2397, 4254, 2712, 4567],
}

def compose(*parts):
    result = pathops.Path()
    for item in parts:
        if isinstance(item, str):
            item = ink(item)
            item.simplify()
        result = pathops.op(result, item, pathops.PathOp.UNION)
    return result


def line(data, width=2.05):
    q = ink(data)
    q.stroke(width, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 2.8)
    q.convertConicsToQuads(.01)
    q.simplify()
    return q


def dot(x, y, r=2.15):
    return ink(f'M{x-r} {y} a{r} {r} 0 1 0 {2*r} 0 a{r} {r} 0 1 0 {-2*r} 0 Z')


def shift(q, x=0, y=0):
    return q.transform(1, 0, 0, 1, x, y)


def foot(x=0, y=0):
    return shift(ink('M0 100 V98 Q10 98 10 89 V82 H19 V89 Q19 98 29 98 V100 Z'), x, y)


def crown(x=0, y=0):
    return shift(ink('M0 0 V2 Q10 2 10 11 V18 H19 V11 Q19 2 29 2 V0 Z'), x, y)


def upright(x=0):
    return compose(crown(x), foot(x), f'M{x+10} 10 h9 v80 h-9 Z')


def upper():
    a = compose(
        'M0 100 V98 Q11 98 14 86 L31 13 Q33 2 23 2 V0 H65 V2 Q53 2 56 14 '
        'L75 87 Q78 98 89 98 V100 H57 V98 Q69 98 66 87 L46 9 Q45 2 40 2 '
        'Q35 2 34 11 L17 86 Q14 98 29 98 V100 Z')
    bars = 'M22 50 H65 V55 H22 Z M21 59 H64 V61 H21 Z'
    yield 'A.plain', compose(a, bars)
    yield 'A', compose(
        shift(a, 30), line('M31 50 C45 72 2 82 1 55 C-1 13 70 15 74 78 Q75 56 104 41'),
        'M15 47 C24 38 34 43 34 55 Q30 46 22 53 L22 55 Z',
        'M95 46 Q103 37 118 40 Q114 47 113 54 H111 Q113 37 95 48 Z')
    yield 'A.long', compose(
        'M0 100 V98 Q11 98 14 86 L31 13 Q33 3 23 3 H21 V1 H67 V3 Q54 3 56 12 '
        'L73 78 Q75 89 85 89 V91 Q76 92 72 100 H70 L47 10 Q46 3 40 3 '
        'Q35 3 34 11 L17 86 Q14 98 29 98 V100 Z',
        bars, line('M13 -2 Q14 2 21 2 H105 C127 2 124 16 118 16 C112 16 112 10 116 11 '
                   'M85 90 H117 Q124 90 124 87'),
        dot(116, 11), dot(124, 87))
    yield 'B', compose(
        'M0 14 Q17 16 48 -3 Q60 16 75 25 L55 36 L47 38 Q58 31 53 24 L43 10 '
        'Q40 6 34 8 L22 14 Q18 15 18 22 V91 Q18 98 26 98 H43 C72 98 72 41 41 42 '
        'L51 37 C88 45 81 100 43 100 H0 V98 Q9 98 9 90 V26 Q9 17 0 17 Z',
        line('M64 30 L36 45 C16 56 24 78 37 78 C50 78 51 61 41 61 C36 61 34 66 37 67'),
        dot(37, 67, 2.9))
    yield 'C', compose(
        'M10 50 C10 22 24 1 49 1 V-1 C16 -1 0 26 0 52 C0 80 21 103 50 103 '
        'V101 C26 101 10 81 10 50 Z',
        line('M12 26 C7 65 43 72 45 51 C46 37 25 35 25 48 C25 54 33 55 34 50 '
             'M46 .1 Q59 -1 74 5 M45 101.7 Q69 105 89 85'),
        dot(34, 50, 2.7), 'M65 2 Q76 6 78 -1 Q82 10 90 16 Q74 6 65 3 Z')
    yield 'C.alt', compose(
        'M29 2 C-3 11 2 55 32 73 Q51 84 62 84 V86 Q54 89 51 101 H49 '
        'C47 89 0 81 0 42 Q0 5 29 0 Z',
        line('M23 3 C48 -7 73 15 57 36 C49 47 34 43 30 35'),
        'M41 11 L52 25 L51 26 C41 17 29 29 37 38 Q41 43 47 42 '
        'C28 47 17 23 39 14 Z')
    yield 'D', compose(
        'M10 100 V98 Q21 98 21 90 V41 Q21 34 10 34 V32 Q24 32 29 20 H30 V89 '
        'Q30 98 39 98 H48 C93 98 101 3 39 3 C15 3 2 19 1 34 Q1 0 42 0 '
        'C110 0 110 100 48 100 Z',
        line('M25 4 C2 12 -7 41 10 47 M73 17 C92 64 49 71 49 49 '
             'C49 35 67 35 67 45 Q67 52 59 50'),
        dot(59, 49, 2.8))
    yield 'E', compose(
        upright(0),
        'M12 0 H73 Q76 17 86 17 Q80 21 66 7 Q62 2 56 2 H12 Z',
        'M12 100 H73 Q76 83 86 83 Q80 79 66 93 Q62 98 56 98 H12 Z',
        'M18 45 Q42 45 42 26 H44 V66 H42 Q42 47 18 47 Z',
        dot(87, 16), dot(87, 84))
    yield 'F', compose(
        'M3 0 H72 Q76 17 86 17 Q80 21 66 7 Q62 2 56 2 H31 Q22 2 22 11 V77 '
        'Q22 88 33 87 L48 86 Q25 89 1 100 L0 98 Q13 95 13 83 V12 Q13 2 3 2 Z',
        line('M27 89 C74 78 64 103 56 97 Q53 94 56 93 M31 58 C29 84 43 71 38 68'),
        'M21 45 Q36 45 43 26 L45 26 Q33 55 32 65 H30 Q33 47 21 47 Z',
        dot(87, 16), dot(56, 93), dot(38, 68))

    yield from middle()
    yield from last()


def letters():
    yield from upper()
    yield from monograms()
    yield from lowercase()
    yield from figures()

def middle():
    yield 'G', compose(
        'M10 50 C10 21 22 1 39 1 V-1 C16 -1 0 23 0 51 C0 80 17 101 41 101 '
        'V99 C21 99 10 78 10 50 Z',
        'M48 1 Q68 14 84 1 Q60 18 69 25 L68 26 Q62 21 56 34 Q59 18 58 10 '
        'Q57 6 48 3 Z',
        line('M35 .2 Q45 -1 56 5 M64 21 C39 46 72 56 70 43 '
             'M81 55 H40 C28 55 27 70 36 65 M38 100 Q57 100 70 82'),
        dot(69, 42, 2.8), dot(36, 65, 2.6),
        'M50 55 H87 V57 Q75 57 75 67 V76 Q75 89 83 100 L81 101 Q72 82 63 89 '
        'Q66 84 66 78 V67 Q66 57 50 57 Z')
    yield 'H', compose(
        upright(87), foot(34), 'M35 12 Q47 12 51 0 H53 V90 H44 V20 Q44 14 35 14 Z',
        line('M13 48 C34 65 45 26 21 26 C-17 26 3 107 52 58 '
             'C84 16 97 43 96 49 Q92 59 82 52'),
        'M12 49 L22 39 C17 49 21 53 27 53 Q18 57 12 49 Z',
        'M74 49 L81 45 Q78 55 90 54 Q80 61 74 49 Z')
    yield 'I', upright()
    yield 'J', compose(
        crown(26),
        'M36 10 H45 V73 Q45 85 39 92 L32 99 Q21 99 13 96 Q36 100 36 75 Z',
        line('M32 96 C-2 109 -8 65 13 63 C30 62 34 82 24 84 Q16 85 15 78'),
        dot(15, 77, 3.8), dot(34, 99, 3))
    yield 'K', compose(
        upright(),
        'M53 0 H90 V2 Q75 2 64 26 Q71 2 53 2 Z',
        line('M15 44 Q32 45 42 46 Q54 45 69 15 M85 1 C113 -3 105 18 98 11 '
             'M77 95 C99 108 122 99 114 87 C109 79 99 91 106 91'),
        dot(98, 11, 2.5), dot(107, 91, 2.5),
        'M34 45 Q45 47 58 47 C54 59 66 93 80 96 L80 98 Q67 95 50 100 V98 '
        'C70 94 51 80 50 60 Q49 48 34 46.5 Z')
    yield 'L', compose(
        upright(),
        'M13 0 H49 Q53 0 54 -2 L55 0 Q54 2 49 2 H13 Z',
        'M12 100 H68 Q71 83 81 83 Q75 79 61 93 Q57 98 51 98 H12 Z',
        dot(54, -1), dot(81, 84))
    yield 'M', compose(
        'M1 11 Q10 11 15 0 H17 L47 61 Q50 71 55 72 L56 74 Q48 78 46 84 L44 83 '
        'C42 67 17 15 10 13 H1 Z',
        'M0 100 V98 Q10 98 10 89 V11 H12.6 V89 Q12.6 98 23 98 V100 Z',
        'M68 0 H92 V2 Q90 3 90 11 V89 Q90 98 100 98 V100 H71 V98 Q81 98 81 89 '
        'V13 Q81 2 68 2 Z',
        line('M48 65 L81 1 H59 C36 1 41 24 54 21 C62 19 60 8 51 11'), dot(51, 12, 2.6))
    yield 'N', compose(
        'M0 0 Q13 2 22 1 L71 79 Q77 89 82 90 V92 Q76 93 73 102 H71 '
        'C69 91 26 24 13 11 Q9 3 0 2 Z',
        'M0 100 V98 Q11 98 11 88 V7 H13.6 V88 Q13.6 98 24 98 V100 Z',
        'M59 0 H86 V2 Q75 2 75 12 V89 H72.4 V12 Q72.4 2 59 2 Z',
        line('M61 1 C33 0 42 24 53 17 C60 13 53 6 50 10 M21 99 '
             'C61 105 55 76 42 81 C33 85 37 92 44 90'),
        dot(50, 10, 2.5), dot(44, 90, 2.5))
    yield 'O', compose(
        'M11 50 C11 19 24 1 42 1 V-1 C16 -1 0 26 0 51 C0 80 17 101 37 101 '
        'V99 C19 99 11 78 11 50 Z',
        'M37 99 C60 99 66 79 66 51 Q66 24 54 18 Q76 23 76 54 Q76 98 37 101 Z',
        line('M40 0 Q44 0 46 2 M61 24 C46 3 20 21 28 37 '
             'C34 51 56 43 49 31 C44 24 35 29 39 33 M31 42 '
             'C63 70 30 83 29 70 Q28 62 35 65'),
        dot(39, 33), dot(35, 65))


def last():
    bowl = compose(
        upright(), 'M17 0 H43 C88 0 88 55 43 56 V54 C74 54 74 2 43 2 H17 Z',
        line('M44 55 C19 57 18 29 35 29 C47 29 48 44 39 44 Q33 44 35 39'),
        dot(36, 39, 3))
    # The curl at the bottom of P takes the place of the ordinary right serif.
    yield 'P', compose(
        bowl, line('M26 99 H43 C61 99 57 77 47 83 Q40 89 48 90'), dot(48, 90))
    yield 'Q', compose(
        'M10 50 C10 21 24 1 39 1 V-1 C15 -1 0 26 0 51 C0 80 17 101 37 101 '
        'V99 C19 99 10 78 10 50 Z',
        'M38 99 C59 99 65 79 65 51 Q65 24 52 18 Q75 23 75 54 Q75 98 38 101 Z',
        line('M37 100 H39 M37 0 Q42 -1 45 2 M60 24 C45 3 21 18 28 35 '
             'C34 49 54 42 49 31 C45 23 34 28 40 33 M27 98 C16 91 24 72 38 78'),
        dot(40, 33, 2.5),
        'M28 76 Q40 72 51 83 Q60 99 72 87 L73 89 L59 104 C48 101 46 75 28 78 Z')
    leg = compose(
        'M39 55 Q46 55 48 46 H50 Q64 91 86 99 V101 Q69 96 63 101 H62 '
        'C62 92 47 58 39 57 Z')
    yield 'R', compose(bowl, leg)
    yield 'R.long', compose(
        bowl, leg, line('M40 1 H97 C120 1 114 20 105 15 Q100 11 106 9 '
                        'M80 98 C119 113 121 82 107 85 Q99 87 106 94'),
        dot(106, 9), dot(106, 94, 2.5))
    yield 'S', compose(
        'M14 12 C7 51 80 23 80 70 Q80 84 67 94 C94 49 28 56 14 44 Q1 32 14 12 Z',
        line('M11 21 Q14 -8 50 2 L65 8 M65 17 L45 60 C29 94 6 65 21 64 '
             'M72 87 C61 109 37 100 19 92'), dot(21, 64, 2.7),
        'M47 1 Q69 12 80 7 L81 9 Q70 11 61 29 Q70 11 47 3 Z',
        'M0 97 Q10 83 28 82 V84 Q18 91 35 97 L34 98 Q12 88 0 99 Z')
    arms = compose(
        'M15 0 H87 Q89 18 99 17 Q93 22 77 6 Q74 2 70 2 H31 Q27 2 23 8 '
        'Q8 22 2 17 Q12 18 15 0 Z', dot(3, 16), dot(98, 16))
    yield 'T.plain', compose(upright(36), arms)
    yield 'T', compose(
        upright(36), arms, line('M41 99 H24 C4 99 4 80 14 81 C22 81 22 91 16 90'),
        dot(16, 90, 2.4))
    yield 'U', compose(
        crown(),
        'M10 12 H19 V78 Q19 95 34 99 Q22 99 3 82 V80 Q10 80 10 70 Z',
        'M55 0 H79 V2 Q69 2 69 13 V70 Q69 80 74 80 L63 93 Q67 85 66.5 76 V13 '
        'Q66.5 2 55 2 Z',
        line('M24 95 Q51 111 69 84 M18 49 C33 84 64 54 46 40 C32 28 21 51 35 54 '
             'C43 56 46 47 38 47'), dot(38, 47, 2.8))
    left = ('M0 0 H28 V2 Q15 2 20 14 L39 80 Q40 88 47 86 L47 88 Q38 91 35 100 H33 '
            'L10 13 Q7 2 0 2 Z')
    yield 'V', compose(
        left, line('M44 87 L70 13 M39 91 C84 74 89 102 75 97 '
                   'M74 8 C109 24 115 5 104 5 Q100 5 102 9'),
        dot(75, 97, 2.6), dot(102, 9),
        'M54 1 Q65 0 91 14 Q71 7 66 24 Q72 3 54 3 Z')
    w = compose(
        left, shift(ink(left), 49), line('M44 87 L67 21 M94 87 L119 12 '
            'M39 91 C59 80 68 95 58 96'), dot(58, 96, 2.5),
        'M108 1 H136 V3 Q123 3 118 18 Q123 3 108 3 Z')
    yield 'W', w
    yield 'W.long', compose(
        w, line('M133 2 H145 C171 2 168 23 157 18 Q151 16 155 13 '
                'M91 91 C124 78 136 99 122 98'),
        dot(155, 13, 2.8), dot(122, 98, 2.5))
    yield 'X', compose(
        'M5 9 Q17 8 18 0 H20 Q25 1 31 12 L75 89 Q80 98 89 98 V100 H58 V98 '
        'Q73 98 65 86 L24 14 Q20 7 5 11 Z',
        'M0 100 V98 Q13 98 22 85 Q16 98 30 98 V100 Z M60 0 H87 V2 Q77 2 68 15 '
        'Q76 2 60 2 Z', line('M17 92 L72 9 M29 99 C62 102 52 78 42 85 Q37 91 45 90 '
                            'M63 1 C38 -4 40 16 50 12 Q55 8 49 7'), dot(45, 90), dot(49, 7))

    yield 'Y', compose(
        'M0 0 H29 V2 Q17 2 23 14 L45 54 V88 Q45 94 52 93 Q34 101 20 100 V98 '
        'Q36 99 36 86 V57 L12 11 Q8 2 0 2 Z',
        line('M43 54 L69 15 Q75 7 83 6 M99 11 C116 17 119 5 113 5 '
             'M44 96 C81 77 93 99 81 99'), dot(113, 5), dot(81, 99, 2.7),
        'M71 12 Q84 -4 94 6 Q99 12 109 12 V13 Q92 11 90 19 H88 Q87 2 71 13 Z')
    yield 'Z', compose(
        'M9 0 H68 Q64 4 61 9 L10 98 H43 Q52 98 53 88 L55 76 Q57 95 64 100 H0 '
        'Q6 93 10 86 L57 2 H28 Q20 2 19 11 L17 26 Q14 5 9 0 Z',
        line('M17 21 Q17 39 9 32 M53 90 C53 57 68 63 65 68'),
        dot(9, 32), dot(65, 68))
    yield '&', compose(
        'M11 20 Q24 10 35 0 Q40 8 54 21 L47 25 Q42 15 31 6 L22 14 Q18 17 25 26 '
        'L68 81 Q73 89 81 88 V90 Q75 93 71 99 Q67 91 62 85 Z',
        'M11 53 C2 69 23 102 35 96 C10 107 -12 77 11 53 Z',
        line('M9 57 C14 44 37 38 51 21 M24 98 Q51 102 65 54'),
        'M53 43 H79 V45 Q67 45 62 65 Q68 45 53 45 Z')


def monograms():
    yield 'C_h', compose(
        'M10 51 C10 21 24 1 40 1 V-1 C19 -1 0 25 0 50 C0 80 19 101 55 101 '
        'V99 C30 99 10 81 10 51 Z',
        line('M37 0 Q48 -2 63 6 M49 99 Q66 102 80 92 M47 32 Q58 20 68 24 '
             'M70 54 C68 65 58 79 66 75'),
        'M52 2 Q65 7 69 0 Q72 9 81 17 Q68 8 52 4 Z',
        'M38 10 Q46 10 48 4 H50 V69 Q50 75 56 75 V77 H36 V75 Q43 75 43 69 V19 '
        'Q43 12 38 12 Z',
        'M60 23 C79 20 84 38 65 65 Q77 26 60 24 Z M64 76 Q69 68 77 71 L72 77 Z')
    yield 'T_h', compose(
        'M13 0 H111 Q112 20 124 18 Q119 23 101 6 Q98 2 91 2 H35 Q27 2 23 8 '
        'Q8 22 2 17 Q12 18 13 0 Z',
        upright(45), line('M60 99 H33 C9 99 15 75 26 76 C38 76 38 93 26 89 '
                          'M46 19 C52 7 25 16 43 26 Q58 34 87 15 '
                          'M92 31 Q103 21 112 24'),
        dot(46, 19), dot(26, 87, 2.3), dot(3, 16), dot(124, 17),
        'M80 18 Q92 12 94 4 H96 V68 Q96 75 102 75 V77 H81 V75 Q89 75 89 68 V26 '
        'Q89 16 80 20 Z M105 24 Q121 19 121 35 V68 Q121 75 127 75 V77 H107 V75 '
        'Q114 75 114 68 V35 Q114 24 105 25 Z')
    yield 'a_n_d', compose(
        dot(3, 88, 2.5), dot(93, 23, 2.5), dot(18, 67, 2.4),
        line('M18 67 Q15 59 24 57 M28 66 L16 82 M14 90 Q16 99 27 88 '
             'M41 46 L54 35 M37 95 Q37 92 44 88 L73 67 Q78 64 76 62 '
             'M33 29 Q35 36 41 32 L85 1 M82 18 Q77 14 69 24 M70 51 Q73 58 83 48'),
        dot(33, 29), dot(37, 95), dot(76, 63),
        'M17 61 Q21 53 30 56 L31 83 L33 84 L25 90 L26 61 Q26 56 17 62 Z '
        'M21 75 Q14 94 21 94 L17 97 Q7 95 21 75 Z',
        'M38 46 Q43 45 46 41 V73 L49 74 L38 81 L42 77 V47 Z '
        'M48 39 Q59 29 59 37 V80 L54 83 V41 Q54 35 48 40 Z',
        'M69 23 L71 21 L70 48 Q70 56 76 53 Q66 59 66 46 V27 Z '
        'M75 8 L85 0 V44 L89 45 L79 51 L81 46 V11 Q81 6 75 10 Z')

def small_stem(long=False):
    y = 0 if long else 22
    return ink(f'M1 {y+7} Q11 {y+7} 13 {y} H15 V69 Q15 75 22 75 V77 H0 V75 '
               f'Q8 75 8 69 V{y+14} Q8 {y+9} 1 {y+9} Z')


def seed():
    return ink('M11 14 C10 12 6 6 6 4 C6 -2 15 -2 15 4 Q15 7 11 14 Z')


def lowercase():
    yield 'a', compose(
        'M8 34 C2 18 34 18 34 36 V69 Q34 75 39 75 V77 Q34 76 27 78 '
        'V36 C27 16 4 25 10 34 Z',
        'M29 40 C-19 58 -1 92 29 73 V70 C5 91 -4 55 29 42 Z', dot(9, 34, 4.1))
    yield 'b', compose(
        'M0 7 Q11 7 13 0 H15 V68 Q15 76 21 76 V78 Q13 78 1 69 V68 Q8 68 8 62 V14 '
        'Q8 9 0 9 Z',
        'M13 31 C46 -3 49 78 21 78 V76 C38 76 38 4 13 34 Z')
    yield 'c', compose(
        'M11 24 C-4 37 10 61 27 64 V66 Q21 70 21 78 H19 C19 72 0 65 0 45 '
        'Q0 30 11 24 Z',
        line('M5 32 C12 17 33 24 26 35'), dot(24, 34, 4))
    yield 'd', compose(
        'M20 9 Q30 8 33 0 H35 V68 Q35 75 41 75 V77 Q35 76 28 78 V18 Q28 10 20 11 Z',
        line('M24 10 C12 13 12 1 18 4'), dot(18, 4, 2.7),
        'M31 31 C-8 -10 -9 109 31 71 V68 C2 103 0 -2 31 34 Z')
    yield 'e', ink(
        'M34 35 L9 57 Q19 71 31 64 L32 65 Q26 70 24 79 C-22 58 10 -1 34 35 Z '
        'M8 55 L26 39 C22 15 -2 26 8 55 Z')
    yield 'f', compose(
        'M0 77 V75 Q8 75 8 68 V26 Q8 21 5 17 Q2 6 12 2 Q5 12 15 20 V68 '
        'Q15 75 22 75 V77 Z M2 30 H24 V32 H2 Z',
        line('M10 5 Q15 -3 24 3 M22 11 Q15 20 22 20'), dot(22, 20, 1.9),
        'M16 1 Q30 -1 29 10 Q25 9 19 14 Q26 2 16 2 Z')
    yield 'g', compose(
        'M7 34 Q24 31 31 22 C52 38 39 70 21 70 Q0 66 7 34 Z '
        'M22 68 C33 68 38 32 21 32 C9 32 9 68 22 68 Z',
        line('M22 37 Q21 16 39 14 M5 81 Q22 68 26 57'),
        'M24 24 Q32 8 45 15 Q42 18 42 22 H41 Q36 14 24 24 Z '
        'M25 51 L30 54 Q27 61 17 72 Q24 61 25 51 Z',
        'M2 82 Q14 69 33 75 C55 80 45 100 28 100 Q13 100 10 98 Q5 97 0 100 '
        'V98 L11 89 Q12 98 27 98 C49 98 48 75 2 82 Z')
    yield 'h', compose(
        small_stem(True),
        'M14 32 C39 7 54 39 29 77 C23 87 21 97 30 97 Q35 97 32 91 L34 90 L41 100 '
        'C18 105 19 88 27 77 C42 47 34 11 14 35 Z')
    yield 'i', compose(seed(), small_stem())
    yield 'j', compose(
        shift(seed(), 1), 'M4 30 Q14 30 15 22 H17 V68 C17 79 27 94 14 99 '
        'C25 84 10 81 10 70 V37 Q10 32 4 32 Z',
        line('M2 90 Q4 105 16 96'), dot(3, 90, 3.1))
    yield 'k', compose(
        small_stem(True),
        line('M14 33 Q27 20 35 25 M38 42 Q35 48 24 52'),
        'M20 28 C46 6 58 44 29 50 C48 44 39 17 20 29 Z '
        'M22 50 Q29 50 31 47 L41 69 Q44 75 48 75 V77 H26 V75 Q36 75 32 69 Z')
    yield 'l', small_stem(True)
    yield 'm', compose(
        small_stem(), shift(foot().transform(.74, 0, 0, .75, 0, 0), 26, 2),
        'M14 31 Q39 11 40 34 V70 H33 V34 Q33 17 14 34 Z '
        'M38 31 C64 8 80 33 57 70 Q55 75 59 73 Q62 70 68 70 V78 '
        'Q61 76 54 78 Q52 74 56 68 C69 39 62 13 38 34 Z')
    yield 'n', compose(
        small_stem(),
        'M14 31 Q40 11 40 35 V68 Q40 75 46 75 V77 H26 V75 Q33 75 33 68 V35 '
        'Q33 17 14 34 Z')
    yield 'o', ink(
        'M4 32 Q18 31 23 22 C48 35 37 78 19 78 C3 78 -5 48 4 32 Z '
        'M19 76 C34 76 36 31.6 18 31.6 C2 31.6 5 76 19 76 Z')

    yield 'p', compose(
        'M1 29 Q11 29 13 22 H15 V85 Q15 91 19 91 V93 L0 101 V99 Q8 96 8 83 '
        'V36 Q8 31 1 31 Z',
        'M14 31 C52 -8 52 108 14 70 V67 C42 102 41 0 14 34 Z')
    yield 'q', compose(
        'M27 22 Q30 29 41 29 V31 Q34 31 34 36 V86 Q34 96 39 99 V101 Q32 95 22 93 '
        'V91 Q27 91 27 85 Z',
        'M28 31 C-10 -9 -10 109 28 70 V67 C0 102 1 0 28 34 Z')
    yield 'r', compose(
        small_stem(),
        'M14 32 Q26 17 38 26 Q34 31 32 32 Q26 23 14 35 Z',
        line('M34 30 C27 36 21 54 30 49'), dot(30, 49, 2.7))
    yield 's', compose(
        'M30 34 C29 21 6 21 6 33 C6 45 34 41 34 61 C34 72 26 79 16 79 '
        'Q-4 77 4 55 L2 53 L3 52 L14 64 L13 65 C3 60 1 76 16 76 C34 76 37 58 16 52 '
        'C-11 44 2 22 16 22 Q32 22 32 34 Z', dot(28, 35, 4))
    yield 's.alt', compose(
        'M26 34 C32 26 10 18 5 30 C0 45 30 45 30 69 Q30 91 1 100 L0 98 '
        'C36 82 34 67 11 52 C-7 39 1 22 14 22 Q30 22 29 34 Z',
        dot(26, 35, 4), line('M1 99 Q17 70 7 72'), dot(7, 72, 2.6))
    yield 't', compose(
        'M0 30 H10 V15 Q14 15 17 11 V30 H28 V32 H17 V65 Q17 77 23 75 Q16 80 8 74 '
        'Q10 72 10 67 V32 H0 Z',
        line('M19 76 Q31 77 29 61'), 'M27 54 Q31 59 30 64 V67 H27 Z')
    yield 'u', compose(
        'M0 29 Q10 29 13 22 H15 V64 Q15 78 23 76 C14 79 13 75 3 69 Q8 69 8 60 '
        'V37 Q8 31 0 31 Z',
        'M26 29 Q36 29 39 22 H41 V68 Q41 75 47 75 V77 Q40 76 34 78 V37 Q34 31 26 31 Z',
        line('M19 76 Q23 78 35 69'))
    yield 'v', compose(
        'M0 29 Q10 29 13 22 H15 V65 Q15 76 21 76 V78 Q15 79 3 69 Q8 69 8 60 '
        'V37 Q8 31 0 31 Z',
        'M21 31 Q28 25 28 21 Q40 25 41 48 Q38 26 21 33 Z',
        line('M20 77 C39 77 47 38 35 32'))
    yield 'w', compose(
        'M0 29 Q10 29 13 22 H15 V65 Q15 76 21 76 V78 Q15 79 3 69 Q8 69 8 60 '
        'V37 Q8 31 0 31 Z',
        'M28 46 Q36 45 36 38 H38 Q39 45 44 46 V47 Q39 47 39 51 V66 Q39 76 46 76 '
        'V78 Q38 77 36 68 Q32 73 28 75 Q32 71 32 65 V52 Q32 47 28 47 Z',
        'M47 31 Q54 25 54 21 Q66 25 67 48 Q64 26 47 33 Z',
        line('M20 77 Q29 77 34 68 M45 77 C65 77 73 38 61 32'))
    yield 'x', compose(
        'M1 30 Q10 29 10 22 H12 L39 69 Q42 75 49 75 V77 H27 V75 Q36 75 32 69 '
        'L13 36 Q10 30 1 32 Z M0 77 V75 Q10 75 15 66 Q10 75 20 75 V77 Z',
        line('M10 73 L40 27'),
        'M30 40 Q37 26 42 22 H44 L48 33 Q40 25 30 40 Z')
    yield 'y', compose(
        'M0 30 Q10 30 10 22 H12 L27 64 Q28 68 31 64 L21 82 Q22 75 19 67 '
        'L8 36 Q6 32 0 32 Z',
        'M28 18 Q32 14 30 9 Q42 10 42 32 Q41 16 28 18 Z',
        line('M26 73 Q51 27 36 19 M23 77 Q11 96 23 99'),
        'M17 93 Q23 100 28 92 L35 99 Q20 105 17 93 Z')
    yield 'z', ink(
        'M4 23 H39 L9 75 H25 Q31 75 31 67 Q31 60 37 56 Q33 67 39 77 H0 L30 25 '
        'H14 Q10 25 10 30 Q10 39 3 42 Q8 35 4 23 Z')

def figures():
    yield '$', compose(
        'M11 3 C-11 20 1 35 22 40 C54 47 54 67 36 75 C60 69 61 42 35 34 '
        'C6 26 2 16 11 3 Z',
        line('M4 13 C13 -7 48 0 48 16 M3 57 C4 76 25 84 43 72 '
             'M22 -3 V82 M30 -3 V82'),
        'M39 2 Q56 18 35 17 Q42 21 38 28 Q60 24 48 9 Z '
        'M6 44 Q12 51 18 53 V55 Q-1 51 12 72 Q-9 58 6 44 Z')
    yield '1', compose(
        'M1 12 Q16 12 19 0 H21 V66 Q21 75 30 75 V77 H0 V75 Q12 75 12 66 V23 '
        'Q12 14 1 14 Z')
    yield '2', compose(
        line('M2 76 C0 61 29 55 40 37 M3 24 C-5 1 29 -7 41 10 M39 73 Q49 72 51 62'),
        'M21 0 C46 0 52 35 22 53 Q52 40 52 21 Q50 1 21 0 Z '
        'M2 12 Q-2 31 19 26 L18 20 Q21 27 26 26 Q21 38 9 32 Q-2 27 2 12 Z '
        'M5 67 Q11 55 28 66 Q47 78 51 62 Q48 83 30 76 C14 68 10 58 5 68 Z')
    tail = compose(line('M23 80 C4 88 8 98 17 98'),
                   'M13 96 Q17 98 18 92 L25 100 Q13 102 11 98 Z')
    yield '3', compose(
        'M2 12 Q-2 27 16 21 L17 17 Q18 23 25 24 Q20 34 8 28 Q-2 22 2 12 Z '
        'M19 0 C45 0 49 35 23 39 Q50 36 50 20 Q49 1 19 0 Z '
        'M22 40 C48 42 47 71 22 80 Q48 74 50 58 Q51 38 21 38 Z',
        line('M3 22 C-5 3 18 -6 36 5 M11 48 Q8 43 24 39 Q29 39 35 35 M32 75 L19 82'),
        dot(11, 48), tail)
    yield '4', compose(
        'M29 0 H44 Q45 29 18 50 Q35 33 34 10 Q34 2 29 2 Z '
        'M0 54 C10 42 55 66 65 54 V56 C54 68 26 49 13 55 Q4 59 0 54 Z '
        'M37 34 Q48 34 50 24 H52 V67 Q52 75 63 75 V77 H31 V75 '
        'Q44 75 44 67 V44 Q44 36 37 36 Z', line('M19 51 L27 41'))
    yield '5', compose(
        'M12 0 Q35 13 44 0 Q36 21 10 10 Z '
        'M4 29 C30 19 43 50 20 70 C53 51 41 11 4 27 Z',
        line('M12 1 L2 34 Q0 40 4 41 M7 28 Q1 32 2 37 '
             'M29 61 C2 85 -1 93 11 98'), dot(4, 41, 2.5),
        'M4 93 Q11 99 12 92 L20 100 Q8 102 4 96 Z')
    yield '6', compose(
        'M20 1 C-4 11 -8 67 21 77 C3 69 6 16 20 1 Z',
        'M37 4 Q53 17 32 19 Q40 21 38 28 C49 26 53 10 37 4 Z '
        'M6 42 Q31 37 30 29 C57 36 57 69 34 76 C50 67 42 37 28 39 L6 44 Z',
        line('M13 8 C29 -10 52 12 45 18 M13 71 Q28 84 43 70'))
    yield '7', compose(
        'M2 0 V14 Q8 2 18 8 Q28 18 38 17 Q52 14 54 0 H51 Q43 17 37 14 '
        'C26 -1 15 -1 5 6 V0 Z '
        'M24 39 Q8 61 9 80 Q9 96 24 100 Q18 91 29 91 V89 Q8 88 24 39 Z',
        line('M5 8 C-1 13 0 26 6 21 M18 50 L44 12'), dot(6, 21, 2.5))
    yield '8', compose(
        'M6 10 Q21 11 34 0 C53 4 47 25 29 36 C52 44 58 61 41 73 '
        'C48 60 43 49 19 43 C4 51 4 69 17 76 Q-17 62 16 41 Q-3 29 6 10 Z '
        'M29 8 Q6 15 12 25 Q15 31 26 35 C42 29 48 8 29 7 Z',
        line('M11 72 Q26 83 44 70'))
    yield '9', compose(
        'M23 0 C-2 2 -11 38 20 48 Q24 40 44 36 L44 32 C-1 55 1 4 23 0 Z '
        'M31 1 C50 16 46 69 24 77 C59 73 65 14 31 1 Z '
        'M12 50 Q11 56 17 59 C9 59 5 69 16 74 Q-9 63 12 50 Z',
        line('M11 7 Q27 -6 40 9 M8 69 Q17 83 36 73'))
    yield '0', ink(
        'M10 11 Q28 9 35 0 C65 17 54 78 26 78 C-4 78 -6 30 10 11 Z '
        'M27 76 C52 76 48 12 27 12 C1 12 4 76 27 76 Z')
    period = dot(5.5, 72, 5.5)
    comma = compose(period, line('M9 72 Q13 80 3 88'))
    yield '.', period
    yield ',', comma
    yield ':', compose(period, shift(period, y=-39))
    yield ';', compose(shift(period, y=-39), period, line('M9 72 Q13 79 4 84'))
    yield '-', ink('M0 43 L10 30 Q22 36 32 29 L23 42 Q10 37 0 43 Z')
    yield '’', compose(shift(period, y=-66), line('M9 6 Q13 10 4 15'))
    yield '!', compose(period, 'M0 0 Q6 3 12 0 Q7 25 7 56 H5 Q5 25 0 0 Z')
    yield '?', compose(
        'M1 10 Q1 22 12 17 Q12 23 18 22 Q14 30 4 24 Q-3 18 1 10 Z '
        'M16 0 C32 2 35 25 21 34 Q42 28 39 13 Q35 0 16 0 Z '
        'M13 48 Q17 53 19 46 L26 54 Q14 58 13 48 Z',
        line('M2 20 C-5 1 22 -7 32 6 M26 30 Q7 43 15 52'), shift(period, 13))

METRICS = dict(cap_height=616, x_height=432, ascent=770, descent=-245,
               win_ascent=770, win_descent=245, line_gap=60)
ALIASES = {"'": '’'}
ORDER = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789&$.,:;-’!?'
OPTIONS = ('A.long', 'R.long', 'W.long', 'A.plain', 'C.alt', 'T.plain', 's.alt',
           'C_h', 'T_h', 'a_n_d')


def drawings(sequence):
    shapes = dict(letters())
    result, windows = {}, {}
    for ch in sequence:
        shape = shapes[ch]
        left, _, right, _ = shape.bounds
        side = (45 if ch in '.,:;-’!?' else 33 if ch[0].isupper() else
                27 if ch in 'ceo' else 30)
        pen = SVGPathPen(None)
        shape.draw(TransformPen(ExtremaPen(pen), (8, 0, 0, -8, side-8*left, 616)))
        result[ch] = dict(path=pen.getCommands(), advance_width=round(8*(right-left))+2*side,
                          preserve_coordinates=True, preserve_commands=True)
        if ch in OTHER:
            windows[ch] = dict(file=CHICAGO, box=OTHER[ch])
        else:
            windows[ch] = dict(file=SHEET, box=WINDOWS[ch])
    return result, windows


def outlines():
    result, windows = drawings(ORDER)
    return {' ': dict(path='', advance_width=262)} | result, windows


def extras():
    return drawings(OPTIONS)


# Distances in font units for fitted pairs, including mortised capitals.
PAIRS = {
    'A.long': {
        -365: 'n',
        -363: 'm u w x',
        -353: 'a',
        -348: 'z',
        -329: 'o',
        -324: 'v',
        -312: 'r',
        -306: 's',
        -297: 'e',
        -258: 'c',
        -154: '. :',
        -128: 'd q t y',
        -108: 'i',
        -84: 'p',
        -72: 'f V W W.long Y',
        -60: 's.alt ; ’',
        -48: 'b g h k l , T T.plain',
        -24: 'j',
    },
    'R.long': {
        -320: 'a m n r u v w x z',
        -306: 's',
        -297: 'e',
        -293: 'o',
        -258: 'c',
        -154: '. :',
        -128: 'd q y',
        -120: 't',
        -96: 'i',
        -72: 'f ;',
        -60: ',',
        -48: 'h k l',
        -36: 's.alt b g p',
        -24: 'j',
    },
    'W.long': {
        -334: 'e',
        -228: 'o',
        -168: 'a c',
        -156: 'm n r u v w , ;',
        -154: '. :',
        -144: 's',
        -132: 'x s.alt A A.long A.plain',
        -128: 'g d p q y',
        -96: 'z j t',
        -95: 'F H S Z',
        -92: 'C G O Q J',
        -84: 'i',
        -72: 'E I K L N P R U',
        -60: 'D X',
        -48: 'f',
        -36: 'h k l',
        -24: 'b B M',
    },
    'C': {
        -346: 'o',
        -326: 'a m n r u v w x z',
        -306: 's',
        -297: 'e',
        -258: 'c',
        -154: '. :',
        -128: 'd q y',
        -108: 'i',
        -96: 't',
        -84: 'p',
        -72: 's.alt h k l',
        -60: 'b f , ;',
        -48: 'g',
        -36: 'j',
    },
    'T': {
        -283: 'r',
        -218: 'e o z',
        -192: 'a',
        -180: 'c',
        -156: 'm n s u v w , ;',
        -154: '. :',
        -144: 's.alt',
        -132: 'x A A.long A.plain',
        -128: 'g d p q y',
        -120: 'j',
        -108: 'i',
        -96: 't',
        -92: 'C G O Q J',
        -84: 'b h k l S U',
        -60: 'f',
        -24: 'B',
    },
    'T.plain': {
        -283: 'r',
        -218: 'e o z',
        -192: 'a',
        -180: 'c',
        -156: 'm n s u v w , ;',
        -154: '. :',
        -144: 's.alt',
        -132: 'x A A.long A.plain',
        -128: 'g d p q y',
        -120: 'j',
        -108: 'i',
        -96: 't',
        -92: 'C G O Q J',
        -84: 'b h k l S U',
        -60: 'f',
        -24: 'B',
    },
    'E': {
        -360: 'x',
        -110: 'a c e m n o r s u v w z d q y . :',
        -108: 'i',
        -96: 't',
        -92: 'H L',
        -84: 'b h k l p',
        -74: 'A',
        -72: 's.alt',
        -60: 'f , ;',
        -36: 'g j',
    },
    'F': {
        -355: 'a',
        -220: 'e o z',
        -180: 'c',
        -156: 'm n r s u v w , ;',
        -154: '. :',
        -144: 's.alt',
        -132: 'x A A.long A.plain',
        -128: 'g d p q y',
        -120: 'j',
        -108: 'i',
        -96: 't',
        -92: 'C G O Q J H L',
        -84: 'b h k l S U',
        -60: 'f',
        -24: 'B',
    },
    'L': {
        -140: 'T.plain V W W.long Y ’',
        -136: 'c e m n o r u v w x z . :',
        -132: 's',
        -128: 'b d h f i k l q t y',
        -120: 'a',
        -84: 'p',
        -72: 's.alt',
        -60: ', ; T',
        -36: 'g j',
    },
    'K': {
        -74: 'A',
        -62: 'a c e m n o r s u v w x z b d h f i k l q t y . : ;',
        -60: ',',
        -36: 's.alt g p',
        -24: 'j',
    },
    'V': {
        -253: 'a c e m n o r s u v w x z',
        -240: 's.alt',
        -156: ', ;',
        -154: '. :',
        -132: 'A A.long A.plain',
        -128: 'g p q y',
        -120: 'd t',
        -95: 'H S Z',
        -92: 'C G O Q J',
        -84: 'j D',
        -72: 'i F',
        -60: 'f X',
        -48: 'E I K L N P R U',
        -36: 'B M',
        -24: 'b h k l',
    },
    'Y': {
        -265: 'a e m n o r s u v w x z',
        -264: 's.alt',
        -258: 'c',
        -156: ', ;',
        -154: '. :',
        -132: 'A A.long A.plain',
        -128: 'g p q t y',
        -108: 'd',
        -95: 'H S Z',
        -92: 'C G O Q J',
        -84: 'j D',
        -72: 'i',
        -60: 'f F X',
        -48: 'B',
        -36: 'E I K L M N P R U',
        -24: 'b h k l',
    },
    'W': {
        -146: 'a c e m n o r s u v w x z s.alt . , : ;',
        -132: 'A A.plain',
        -128: 'g p q t y',
        -120: 'd A.long',
        -95: 'B D H M S X Z',
        -92: 'C G O Q J',
        -84: 'f',
        -72: 'i j',
        -48: 'h k l F',
        -36: 'b',
        -24: 'E I K L N P R U',
    },
    'P': {
        -132: 'A.long A.plain',
        -92: 'J L',
        -60: 'A',
        -48: 'C G O Q H',
        -41: 'a e o z b g d h j k l q . ,',
        -36: 'c x s.alt f : ;',
        -24: 'm n r s u v w i p t y',
    },
    'S': {
        -68: 'j p t y',
        -60: 'c e u v w s.alt g',
        -48: 'o d q . , : ; A',
        -36: 'm n r s x z f i',
        -24: 'a b h k l',
    },
    'A': {
        -140: 'T.plain V W W.long Y ’',
        -96: 'T',
    },
    'A.plain': {
        -140: 'T.plain V W W.long Y ’',
        -96: 'T',
    },
    'R': {
        -140: 'V W W.long Y ’',
        -108: 'T T.plain',
        -92: 'H',
        -24: 'L',
    },
    'I': {
        -74: 'A',
    },
    'O': {
        -70: 'T V W Y',
        -24: 'A',
    },
    'G': {
        -24: 'A',
    },
    'B': {
        -70: 'T V W Y',
        -24: 'A',
    },
    'D': {
        -70: 'T V W Y',
        -24: 'A',
    },
    'H': {
        -74: 'A',
    },
    'N': {
        -74: 'A',
    },
    'X': {
        -74: 'A',
    },
    'U': {
        -74: 'A',
    },
    'M': {
        -74: 'A',
    },
    'Q': {
        -70: 'T V W Y',
    },
    'r': {
        -38: 'a e c o . ,',
    },
    'v': {
        -38: 'a . ,',
    },
    'w': {
        -38: 'a . ,',
    },
    'y': {
        -38: 'a . ,',
        -24: 'e c o',
    },
}


def positioning(glyph_name):
    def name(key):
        return key if len(key) > 1 else glyph_name(key)

    lines = ['languagesystem DFLT dflt;', 'languagesystem latn dflt;', '',
             '@Letters = [A-Z a-z A.long R.long W.long A.plain C.alt T.plain s.alt C_h T_h];',
             'feature dlig {',
             '  sub C h by C_h;', '  sub T h by T_h;',
             "  ignore sub @Letters a' n' d', a' n' d' @Letters;",
             "  sub a' n' d' by a_n_d;", '} dlig;', '',
             'feature ss01 {', '  featureNames { name "Mortised A R W"; };',
             '  sub A by A.long;', '  sub R by R.long;', '  sub W by W.long;',
             '} ss01;', '',
             'feature ss02 {', '  featureNames { name "Plain A and T"; };',
             '  sub A by A.plain;', '  sub T by T.plain;', '} ss02;', '',
             'feature ss03 {', '  featureNames { name "Pointed C"; };',
             '  sub C by C.alt;', '} ss03;', '',
             'feature ss04 {', '  featureNames { name "Descending s"; };',
             '  sub s by s.alt;', '} ss04;', '', 'feature kern {']
    for left, pairs in PAIRS.items():
        for distance, group in pairs.items():
            for right in group.split():
                lines.append(f'  pos {name(left)} {name(right)} {distance};')
    return '\n'.join(lines + ['} kern;', ''])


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
