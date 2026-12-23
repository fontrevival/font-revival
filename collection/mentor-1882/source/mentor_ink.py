"""Mentor by Carl Müller. Drawings follow the face on D12,796 and the
detached shade on pages 166 and 367 of the Palmer & Rey and Chicago books.
The top is at 0 and the baseline at 84. The positive y axis points down.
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


def face(solid, shade='', counters=()):
    shape = ink(solid)
    shape.simplify()
    for cut in counters:
        shape = pathops.op(shape, ink(cut), pathops.PathOp.DIFFERENCE)
    if shade:
        lines = ink(shade)
        lines.stroke(2, pathops.LineCap.ROUND_CAP, pathops.LineJoin.MITER_JOIN, 3)
        lines.convertConicsToQuads(.02)
        shape = pathops.op(shape, lines, pathops.PathOp.UNION)
    return shape


# The fork, hollow flanks and slight swelling towards the slab repeat
# across several letters. The fine stroke is interrupted below each fork.
TOP = ('M0 8.5 L3.9 0 H24 L29.5 8.5 L35 0 ')
BOTTOM = ('L35 84 L29.5 75.5 L24 84 H3.9 L0 75.5 '
        'C18 79 20.5 71 20.5 42 C20.5 13 18 5 0 8.5 Z')
HAIR = 'M4 13 C11 12 14 14 15.8 20 M5 89 H28 L29.6 86.5 '
FOOT = 'M40 89 H60 L64 79.5 '
EDGE = 'M61 4 L65 13.5 C47 10 44 17 44 42 Q44 70 54 71 '
IBAR = ('M0 8.5 L3.9 0 H24 L29.5 8.5 L35 0 H55 L59 8.5 '
        'C41 5 39 13 39 42 C39 71 41 79 59 75.5 '
        'L55 84 ' + BOTTOM)


def letters():
    yield 'A', face(
        'M25 8.5 L29 0 H51 L56 8.5 L61 0 H84 L88 8.5 '
        'C72 6 70 11 77 27 L91 58 C98 73 103 78 116 75.5 '
        'L112 84 H93 L87 75.5 L82 84 H59 L55 75.5 '
        'C75 79 78 74 70 57 L68 54 Q51 59 34 54 L32 59 '
        'C26 75 29 78 46 75.5 L42 84 H27 L22 75.5 L16 84 H3 L0 75.5 '
        'C12 78 18 75 24 60 L37 26 C43 10 41 6 25 8.5 Z',
        'M29 13 Q34 12 35.5 15 M90 4 L94 13 C79 11 78 13 84 27 '
        'L96 54 Q103 71 109 71 M49 26 L43 43 '
        'M36 66 L37.8 60.5 Q52 64 66 60 M5 89 H20 L22 86 M32 89 H46 L51 79 '
        'M64 89 H86 L88 86 M98 89 H116 L121 79',
        ['M37 46 Q51 50 65 46 L50 12 Z'])
    yield 'B', face(
        TOP + 'H69 C109 0 102 35 82 40 C111 47 104 84 74 84 ' + BOTTOM,
        HAIR + 'M40 89 H77 C106 89 115 54 95 41 '
        'M95 41 C106 32 106 13 97 6 M45 29 Q45 13 59 13 Q69 13 71.5 20 '
        'M54 71 Q44 69 45 50 H59 Q73 50 75 58',
        ['M39.5 36 H59 C82 36 82 8 59 8 C42 8 39.5 10 39.5 36 Z',
         'M39.5 44.5 C39.5 71 41 76 59 76 C86 76 86 44.5 60 44.5 Z'])
    yield 'C', face(
        'M74 4 L74 25 L65 29 C62 16 55 7 43 7 '
        'C27 7 22 20 22 42 C22 64 28 77 44 77 '
        'Q65 77 68 52 L76 55 C73 75 62 86 42 86 '
        'C17 86 0 68 0 42 C0 17 18 -1.5 42 -1.5 Q52 -1.5 62 4 '
        'L66 -1.5 Z',
        'M79 8 V29 L67 34 M81 59 C73 101 24 101 12 79 '
        'M38 72 Q27 66 27 42 C27 19 37 5 54 15')
    yield 'D', face(
        TOP + 'H63 C85 0 101 17 101 42 C101 69 85 84 63 84 ' + BOTTOM,
        HAIR + 'M40 89 H68 C105 89 119 33 97 13 '
        'M51 71 Q45 68 45 54 V31 Q45 9 66 14',
        ['M40 42 C40 68 42 76 60 76 C75 76 80 62 80 42 '
         'C80 21 75 8 60 8 C42 8 40 16 40 42 Z'])
    yield 'E', face(
        TOP + 'H90 V21 L77 27 Q74 8 57 8 C43 8 40 14 40 37 '
        'Q59 39 54 23 L63 27 V55 L54 59 Q58 43 40 45 '
        'C40 69 42 76 58 76 Q76 76 79 53 L92 59 V84 ' + BOTTOM,
        HAIR + 'M45 32 Q44 12 57 13 Q68 13 70 18 M95 5 V25 L80 32 '
        'M68 32 V59 L58 64 M46 56 V50 L50 50 M45.5 60 Q46 70 53 71 '
        'M40 89 H97 V64')
    yield 'F', face(
        TOP + 'H90 V21 L77 27 Q74 8 57 8 C43 8 40 14 40 37 '
        'Q59 39 54 23 L63 27 V55 L54 59 Q58 43 40 45 '
        'C40 71 42 79 61 75.5 L57 84 ' + BOTTOM,
        HAIR + 'M45 32 Q44 12 57 13 Q68 13 70 18 M95 5 V25 L80 32 '
        'M68 32 V59 L58 64 M46 56 V50 L50 50 M45.5 60 Q46 70 53 71 '
        'M40 89 H62 L66 79')
    yield 'G', face(
        'M82 4 V24 L72 29 C68 16 60 7 46 7 C28 7 22 21 22 42 '
        'C22 64 30 77 44 77 C64 77 72 49 46 55 L50 46 H66 '
        'L71 54 L77 46 H94 L98 55 C83 52 79 59 83 84 H76 L70 77 '
        'C44 98 0 82 0 42 C0 10 29 -13 70 5 L74 -1.5 Z',
        'M87 8 V28 L75 34 M38 72 Q27 67 27 42 Q27 4 56 14 '
        'M9 76 Q32 102 68 85 M51 59.5 Q58 59 58.5 63 M100 50 L104 60 '
        'C88 57 85 62 89 89 H79')
    yield 'H', face(
        TOP + 'H53 L57 8.5 C41 6 39.5 12 39.5 38 Q60 43 79 38 '
        'C79 12 77 6 61 8.5 L65 0 H83 L88 8.5 L94 0 H115 L119 8.5 '
        'C101 5 98.5 13 98.5 42 C98.5 71 101 79 119 75.5 '
        'L115 84 H94 L88 75.5 L83 84 H65 L61 75.5 '
        'C77 78 79 72 79 46 Q60 51 39.5 46 C39.5 72 41 78 57 75.5 L53 84 ' + BOTTOM,
        HAIR + 'M45 34 Q43 11 55 13 M45 52 Q59 56 73 53 M45 57 Q45 69 51 71 '
        'M40 89 H57 L60 83 M66 13 Q71 12 72 17 M70 89 H87 L89 86 '
        'M99 89 H119 L124 79 M121 4 L125 13.5 C107 10 103.5 17 103.5 42 Q104 70 114 71')
    yield 'I', face(IBAR, HAIR + EDGE + FOOT)
    yield 'J', face(
        'M22 8.5 L26 0 H46 L51.5 8.5 L57 0 H77 L81 8.5 '
        'C63 5 61 13 61 42 V56 C61 76 50 86 30 86 C-4 86 -9 47 11 47 '
        'C26 47 29 65 15 69 Q19 77 30 77 Q42 77 42 57 V42 '
        'C42 13 40 5 22 8.5 Z',
        'M26 13 Q33 12 37 20 M83 4 L87 13.5 C68 10 66 17 66 42 V61 '
        'C66 94 29 98 15 87 M26 70 Q33 63 27 53')
    yield 'K', face(
        TOP + 'H54 L58 8.5 C40 5 39 13 39 51 L78 18 C86 10 82 7 67 8.5 '
        'L71 0 H86 L92 8.5 L98 0 H112 L116 8.5 Q106 6 94 16 L75 33 '
        'L105 68 Q113 78 122 75.5 L118 84 H99 L93 75.5 L88 84 H71 L67 75.5 '
        'C96 79 73 62 61 46 L39 63 Q41 79 58 75.5 L54 84 ' + BOTTOM,
        HAIR + 'M60 4 L64 13 C46 10 44 17 44 39 M47 64 L60 53 M71 13 L76 13 '
        'M118 4 L122 13 Q111 10 101 18 L82 34 L108 65 L114 70 '
        'M40 89 H58 L63 79 M76 89 H92 L94 86 M104 89 H122 L127 79')
    yield 'L', face(
        TOP + 'H56 L60 8.5 C42 5 40 13 40 42 C40 68 43 76 58 76 '
        'Q76 76 79 53 L92 59 V84 ' + BOTTOM,
        HAIR + 'M62 4 L66 13 C48 10 45 17 45 42 Q45 69 55 71 M40 89 H97 V64')
    yield 'M', face(
        'M0 8.5 L4 0 H26 L31 8.5 L36 0 H62 L66 8.5 '
        'C46 6 49 12 56 26 L71 59 L87 23 C93 10 94 6 76 8.5 '
        'L80 0 H105 L111 8.5 L116 0 H141 L145 8.5 '
        'C127 5 125 13 125 42 C125 71 127 79 145 75.5 '
        'L141 84 H121 L115 75.5 L110 84 H89 L85 75.5 '
        'C103 79 105 71 105 42 V14 L70 84 H62 L28 15 V49 '
        'C28 71 31 79 48 75.5 L44 84 H29 L24 75.5 L18 84 H4 L0 75.5 '
        'C17 79 20 71 20 49 V35 C20 12 17 6 0 8.5 Z',
        'M4 13 Q11 11 15 20 M5 89 H22 L24 86 M34 89 H48 L53 79 '
        'M33 37 Q31 69 42 71 M68 4 L72 13 C55 11 55 13 62 26 L71 46 '
        'M80 13 H86 M67 89 H74 L100 37 M94 89 H114 L116 86 '
        'M126 89 H145 L150 79 M147 4 L151 13 C133 10 130 17 130 42 Q130 70 140 71')
    yield 'N', face(
        'M0 8.5 L4 0 H18 L23 8.5 L28 0 H39 L86 64 V35 '
        'C86 12 83 6 66 8.5 L70 0 H86 L91 8.5 L97 0 H111 L115 8.5 '
        'C98 6 95 12 95 35 V84 H77 L27 20 V49 C27 71 30 79 47 75.5 '
        'L43 84 H28 L23 75.5 L18 84 H4 L0 75.5 C16 79 19 71 19 49 V35 '
        'C19 12 16 6 0 8.5 Z',
        'M4 13 Q11 11 14 20 M5 89 H22 L24 86 M33 89 H47 L52 79 '
        'M32 37 Q30 69 41 71 M46 1 L81 49 M70 13 Q77 11 80 20 '
        'M117 4 L121 13 C103 10 100 17 100 35 V89 H82')
    bowl = ('M43 -1.5 C68 -1.5 86 17 86 42 C86 67 68 85.5 43 85.5 '
            'C18 85.5 0 67 0 42 C0 17 18 -1.5 43 -1.5 Z')
    middle = ('M43 6.5 C58 6.5 63 18 63 42 C63 66 58 77.5 43 77.5 '
              'C28 77.5 23 66 23 42 C23 18 28 6.5 43 6.5 Z')
    inside = 'M36 70 C25 63 21 0 51 14 '
    yield 'O', face(
        bowl, inside + 'M80 12 C103 37 94 90.5 45 90.5 Q24 90.5 13 80', [middle])
    yield 'P', face(
        TOP + 'H78 C112 0 112 45 78 45 H40 C40 71 42 79 61 75.5 L57 84 ' + BOTTOM,
        HAIR + 'M45 31 Q45 9 71 14 Q76 15 77 18 '
        'M101 6 C119 26 105 50 80 50 H45 Q45 70 54 71 M40 89 H62 L66 79',
        ['M39.5 37 H61 C89 37 89 8 61 8 C43 8 39.5 11 39.5 37 Z'])
    yield 'Q', face(
        'M43 -1.5 C68 -1.5 86 17 86 42 Q86 68 62 81 '
        'Q71 106 79 90 L85 94 C80 110 57 112 51 92 Q50 85.5 43 85.5 '
        'C18 85.5 0 67 0 42 C0 17 18 -1.5 43 -1.5 Z',
        'M34 63 C25 49 26 3 51 14 M80 12 C102 34 94 67 70 84 '
        'M64 110 Q80 121 90 98 M13 80 Q24 91 45 91',
        ['M33 71 Q45 61 56 72 Q63 66 63 42 C63 18 58 6.5 43 6.5 '
         'C28 6.5 23 18 23 42 C23 65 27 77.5 43 77.5 Q43 69 33 71 Z'])
    yield 'R', face(
        TOP + 'H76 C108 0 112 36 84 44 C111 50 88 81 116 75.5 L112 84 H94 '
        'C63 84 93 46 62 46 H40 C40 71 42 79 61 75.5 L57 84 ' + BOTTOM,
        HAIR + 'M45 31 Q45 9 66 14 Q73 15 75 20 '
        'M101 5 Q118 25 94 44 C109 55 99 69 110 71 '
        'M54 71 Q44 68 45 51 H60 Q69 51 71 58 M40 89 H62 L66 79 '
        'M85 87 Q91 90 116 89 L121 79',
        ['M39.5 37 H61 C89 37 89 8 61 8 C43 8 39.5 11 39.5 37 Z'])
    yield 'S', face(
        'M75 4 V22 L67 26 C62 14 48 7 30 7 C7 7 5 28 28 29 '
        'C56 32 79 31 79 57 C79 87 45 92 14 80 L9 86 L1 82 V60 L11 56 '
        'C15 84 68 84 68 64 C68 42 0 63 0 24 Q0 -2 32 -2 Q50 -2 61 5 L67 -1 Z',
        'M80 9 V26 L70 31 M17 17 Q26 8 45 15 M9 47 C26 59 55 51 62 63 '
        'M15 87 Q40 97 64 86 Q89 76 83 50 Q81 43 77 39 M7 89 L11 92 L15 87 '
        'M17 60 Q19 66 26 69')
    yield 'T', face(
        'M0 0 H47 L52.5 8.5 L58 0 H106 V23 L94 28 Q92 8 78 8 '
        'C65 8 62 15 62 42 C62 71 64 79 83 75.5 L79 84 H58 L52.5 75.5 '
        'L47 84 H27 L23 75.5 C41 79 43 71 43 42 C43 15 40 8 27 8 '
        'Q13 8 11 28 L0 23 Z',
        'M16 30 Q18 9 33 14 M111 5 V27 L97 33 M77 13 Q66 13 67 42 '
        'Q67 70 77 71 M32 89 H51 L53 86 M63 89 H83 L88 79')
    yield 'U', face(
        TOP + 'H57 L61 8.5 C43 5 40 13 40 36 V53 Q40 77 66 77 '
        'Q92 77 92 53 V36 C92 13 89 5 72 8.5 L76 0 H91 L96 8.5 L101 0 H116 '
        'L120 8.5 C103 5 100 13 100 36 V54 C100 96 20.5 96 20.5 54 V36 '
        'C20.5 13 18 5 0 8.5 Z',
        'M4 13 Q11 12 15 20 M63 4 L67 13 C49 10 45 17 45 36 V53 Q45 67 55 70 '
        'M76 13 Q83 12 86 20 M122 4 L126 13 C108 10 105 17 105 36 V56 '
        'C105 95 45 99 28 79')
    yield 'V', face(
        'M0 8.5 L4 0 H26 L31 8.5 L36 0 H58 L62 8.5 C45 6 43 9 49 24 '
        'L68 71 L86 23 C90 10 89 6 73 8.5 L77 0 H92 L97 8.5 L102 0 H118 '
        'L122 8.5 C107 6 102 10 96 24 L83 59 C78 74 80 78 96 75.5 L92 84 '
        'H70 L64 75.5 L59 84 H33 L29 75.5 C45 78 48 75 42 59 L28 24 '
        'Q20 5 0 8.5 Z',
        'M5 13 Q18 12 23 24 L37 60 Q40 69 37 70 '
        'M64 4 L68 13 C52 11 48 11 55 26 L68 58 M78 13 H84 '
        'M124 4 L128 13 Q109 10 102 24 L88 61 Q85 69 90 70 '
        'M38 89 H63 L65 86 M75 89 H96 L101 79')
    yield 'W', face(
        'M0 8.5 L4 0 H22 L28 8.5 L33 0 H55 L59 8.5 C40 6 38 10 44 27 '
        'L56 62 L78 0 H96 L118 65 L130 24 C134 10 134 6 117 8.5 L121 0 H136 '
        'L141 8.5 L146 0 H161 L165 8.5 C148 6 144 12 139 27 L128 61 '
        'C124 74 127 78 144 75.5 L140 84 H117 L112 75.5 L107 84 H87 L83 75.5 '
        'C98 78 101 74 96 58 L81 15 L66 59 C61 74 63 78 79 75.5 L75 84 H56 '
        'L51 75.5 L46 84 H24 L20 75.5 C37 78 41 74 35 57 L23 24 Q17 5 0 8.5 Z',
        'M5 13 Q14 12 18 22 L30 57 M61 4 L65 13 Q42 8 50 28 L56 46 '
        'M102 4 L117 48 M81 33 L71 61 Q69 69 74 70 '
        'M122 13 Q127 12 128 15 M167 4 L171 13 Q151 10 145 27 L133 62 Q131 70 139 70 '
        'M29 89 H50 L52 86 M61 89 H79 L82 83 M92 89 H111 L113 86 M122 89 H144 L149 79')
    yield 'X', face(
        'M0 8.5 L4 0 H25 L30 8.5 L35 0 H58 L62 8.5 Q39 6 50 18 L63 33 '
        'L77 20 Q91 6 67 8.5 L71 0 H85 L91 8.5 L96 0 H115 L119 8.5 '
        'C108 7 104 8 94 16 L68 39 L95 66 C104 75 108 77 120 75.5 '
        'L116 84 H96 L90 75.5 L85 84 H61 L57 75.5 Q81 78 68 64 L54 49 '
        'L40 63 Q26 78 50 75.5 L46 84 H30 L24 75.5 L18 84 H3 L0 75.5 '
        'C12 77 17 76 27 67 L49 44 L24 18 Q15 7 0 8.5 Z',
        'M5 13 Q13 12 20 20 L42 44 M60 13 H55 L63 22 '
        'M72 13 L77 13 M121 4 L125 13 C112 11 108 12 98 20 L76 39 L101 64 '
        'M45 66 L54 57 M6 89 H22 L24 86 M35 89 H50 L54 81 '
        'M66 89 H89 L91 86 M101 89 H120 L125 79')
    yield 'Y', face(
        'M0 8.5 L4 0 H25 L31 8.5 L36 0 H58 L62 8.5 Q39 6 50 19 L68 41 '
        'L85 19 Q96 6 71 8.5 L75 0 H91 L96 8.5 L101 0 H117 L121 8.5 '
        'Q108 6 97 18 L72 50 Q68 79 91 75.5 L87 84 H66 L61 75.5 L56 84 '
        'H34 L30 75.5 Q52 79 50 50 L26 21 Q13 6 0 8.5 Z',
        'M5 13 Q12 12 22 23 L45 52 M64 4 L68 13 Q51 11 56 17 L68 32 '
        'M76 13 H82 M123 4 L127 13 Q111 11 101 23 L77 52 Q76 68 85 71 '
        'M39 89 H60 L62 86 M71 89 H91 L96 79')
    yield 'Z', face(
        'M0 0 H73 V11 L21 75 H42 Q61 75 63 53 L74 59 V84 H0 V73 L50 9 H33 '
        'Q11 9 11 26 L0 21 Z',
        'M16 28 Q17 12 39 14 M78 5 V15 L34 70 M5 89 H79 V64')
    yield '&', face(
        'M22 34 Q16 27 16 18 C16 -10 60 -8 60 16 Q60 26 47 33 L62 51 '
        'L69 34 H89 L93 41 Q79 37 71 58 Q83 79 95 75.5 L91 84 H60 L56 79 '
        'C42 94 0 89 0 62 Q0 43 22 34 Z',
        'M43 19 Q42 15 45 13 M54 33 Q70 21 63 9 M95 37 L99 46 Q84 41 77 58 '
        'M65 89 H95 L100 79 M27 53 Q23 65 35 71 M14 87 Q29 99 57 86',
        ['M41 27 C50 24 53 7 42 7 Q30 8 41 27 Z',
         'M31 43 C7 65 35 88 52 70 Q47 60 31 43 Z'])
    yield 'Æ', face(
        'M44 8.5 L48 0 H80 L86 8.5 L91 0 H147 V21 L134 27 Q131 8 114 8 '
        'C100 8 97 14 97 37 Q116 39 111 23 L120 27 V55 L111 59 Q115 43 97 45 '
        'C97 69 99 76 115 76 Q133 76 136 53 L149 59 V84 H93 L87 75.5 '
        'L81 84 H60 L56 75.5 Q78 79 76 58 Q57 62 40 57 Q20 79 48 75.5 '
        'L44 84 H29 L23 75.5 L18 84 H4 L0 75.5 C15 78 20 70 27 61 '
        'L54 23 Q68 5 44 8.5 Z',
        'M49 13 H54 M66 32 L54 46 M36 69 L42 63 Q57 67 70 64 M102 32 Q101 10 123 15 '
        'M152 5 V25 L137 32 M125 32 V59 L115 64 M102 51 H107 M103 56 Q103 69 110 71 '
        'M5 89 H22 L24 86 M34 89 H48 L53 79 M65 89 H85 L87 86 M98 89 H154 V64',
        ['M46 49 Q60 53 76 50 V11 Z'])
    yield 'Œ', face(
        'M42 0 H69 L74.5 8.5 L80 0 H134 V21 L121 27 Q118 8 101 8 '
        'C87 8 84 14 84 37 Q103 39 98 23 L107 27 V55 L98 59 Q102 43 84 45 '
        'C84 69 86 76 102 76 Q120 76 123 53 L136 59 V84 H82 L76 75.5 L70 84 '
        'H42 C14 84 0 68 0 42 C0 16 14 0 42 0 Z',
        inside + 'M89 32 Q88 10 110 15 M139 5 V25 L124 32 M112 32 V59 L102 64 '
        'M89 51 H94 M90 56 Q90 69 97 71 M17 82 Q25 89 44 89 H74 L76 86 M87 89 H141 V64',
        ['M43 8 C27 8 23 18 23 42 C23 66 27 76 43 76 '
         'C59 76 64 66 64 42 C64 18 59 8 43 8 Z'])
    stop = ('M0 73.5 A10.5 10.5 0 1 0 21 73.5 A10.5 10.5 0 1 0 0 73.5 Z')
    stop_shade = 'M25 71 Q29 89 10 89 '
    comma = ('M10 84 C-4 81 -2 63 10 63 C26 63 23 90 5 98 L2 94 Q11 90 10 84 Z')
    comma_shade = 'M25 71 Q30 92 8 103 '
    colon = 'M0 42.5 A10.5 10.5 0 1 0 21 42.5 A10.5 10.5 0 1 0 0 42.5 Z '
    colon_shade = 'M25 40 Q29 58 10 58 '
    yield '.', face(stop, stop_shade)
    yield ',', face(comma, comma_shade)
    yield '’', face(
        'M10 21 C-4 18 -2 0 10 0 C26 0 23 27 5 35 L2 31 Q11 27 10 21 Z',
        'M25 8 Q30 29 8 40')
    yield '-', face('M0 35 H35 V52 H0 Z', 'M40 40 V57 H5')
    yield ':', face(colon + stop, colon_shade + stop_shade)
    yield ';', face(colon + comma, colon_shade + comma_shade)
    yield '!', face(
        'M8 57 C8 37 0 30 0 17 C0 -8 24 -8 24 17 C24 30 16 37 16 57 Z '
        'M1.5 73.5 A10.5 10.5 0 1 0 22.5 73.5 A10.5 10.5 0 1 0 1.5 73.5 Z',
        'M27 9 C35 27 21 38 21 58 M27 71 Q31 89 12 89')
    yield '?', face(
        'M20 56 C17 31 38 39 38 19 Q38 3 16 10 C29 21 16 35 5 28 '
        'C-8 20 4 -1 28 -1 C49 -1 58 7 58 20 C58 43 29 36 30 56 Z '
        'M15 73.5 A10.5 10.5 0 1 0 36 73.5 A10.5 10.5 0 1 0 15 73.5 Z',
        'M26 16 Q28 24 24 29 M60 11 C73 44 34 37 35 56 '
        'M41 71 Q44 89 25 89 M25 59.5 H30')
    yield '$', face(
        'M31 -6 H36 V-1 C69 -1 74 29 56 29 C44 29 42 17 49 11 Q45 7 36 7 '
        'V31 C83 32 80 84 36 84 V90 H31 V84 C-6 84 -8 53 10 53 '
        'C21 53 25 65 16 72 Q20 77 31 77 V48 C-12 46 -9 0 31 -1 Z',
        'M41 13 V26 M69 14 Q75 26 60 33 M25 59 Q29 67 24 70 M41 56 V71 '
        'M21 21 Q22 16 26 15 M7 44 Q14 51 26 52 M69 42 Q91 81 41 89 V95 H36 '
        'M11 84 Q18 88 26 88',
        ['M31 7 C12 7 10 31 31 31 Z', 'M36 48 V77 C62 76 62 48 36 48 Z'])
    yield '1', face(
        'M0 17 Q15 13 21 0 H36 V48 C36 71 38 79 55 75.5 L51 84 H33 '
        'L28 75.5 L22 84 H4 L0 75.5 C17 79 19 71 19 48 V20 Q10 25 0 26 Z',
        'M5 30 L14 28 M41 5 V48 Q41 69 49 71 M9 89 H26 L28 86 M38 89 H55 L60 79')
    yield '2', face(
        'M0 84 Q0 60 25 49 C61 33 52 -1 15 11 C27 24 17 41 5 34 '
        'C-9 24 5 -1 31 -1 C53 -1 67 8 67 23 C67 51 25 47 12 68 H35 '
        'Q55 68 56 52 L66 57 V84 Z',
        'M26 24 Q26 34 18 38 M66 8 Q80 29 62 43 M27 62 Q34 58 46 55 M5 89 H71 V62')
    yield '3', face(
        'M31 35 C54 36 56 -2 20 10 C30 24 21 34 11 29 C-4 21 4 -1 33 -1 '
        'C65 -1 78 25 53 37 C86 51 68 85 32 85 C-4 85 -9 49 11 49 '
        'C21 49 27 62 16 71 C25 82 52 81 52 60 Q52 42 31 42 Z',
        'M28 16 Q32 25 24 31 M67 11 Q78 26 61 36 M36 47 Q45 47 46 54 '
        'M26 58 Q30 66 24 71 M16 86 C28 98 81 91 75 53')
    yield '4', face(
        'M1 42 L47 0 H64 V49 H84 V56 H64 Q62 79 83 75.5 L79 84 H61 L56 75.5 '
        'L50 84 H29 L25 75.5 Q48 79 46 56 H1 Z',
        'M69 5 V44 M89 54 V61 H69 Q69 69 76 71 M6 61 H41 '
        'M34 89 H54 L56 86 M66 89 H83 L88 79 M19 43 L41 23',
        ['M6 49 H46 V12 Z'])
    yield '5', face(
        'M3 43 L10 0 H22 Q45 13 61 0 H70 Q52 29 15 16 L12 35 '
        'C35 24 70 30 70 54 C70 87 14 94 2 69 C-6 51 19 44 20 60 '
        'Q21 66 16 69 C30 81 51 74 51 55 C51 34 24 33 10 47 Z',
        'M20 23 Q55 34 74 4 M18 29 L19 23 M17 48 Q33 36 45 47 '
        'M25 60 Q26 66 23 68 M69 40 C96 79 31 105 13 84')
    yield '6', face(
        'M22 34 C45 22 71 30 71 56 C71 95 0 101 0 44 C0 13 18 -1 42 -1 '
        'C74 -1 72 29 54 29 C42 29 44 15 50 11 Q24 1 22 34 Z',
        'M28 26 Q30 12 42 14 M71 14 Q75 26 63 31 M10 80 C26 103 97 87 73 42 '
        'M32 46 Q38 42 43 45 M27 58 Q27 68 34 71',
        ['M21 44 C21 70 24 77 37 77 Q52 77 52 57 Q52 27 21 44 Z'])
    yield '7', face(
        'M0 0 H71 V10 C46 31 30 49 29 84 H9 Q13 46 51 17 H28 '
        'Q11 17 10 31 L0 26 Z',
        'M15 33 Q16 20 36 22 M76 5 V14 Q33 46 34 89 H14')
    yield '8', face(
        'M15 40 C-4 33 -1 -1 36 -1 C75 -1 76 33 56 40 C80 46 76 86 36 86 '
        'C-4 86 -10 48 15 40 Z',
        'M68 8 Q80 26 65 40 M14 85 Q21 90 38 90 Q83 90 75 56 Q72 44 65 40 '
        'M27 29 Q24 11 42 13 M27 66 Q24 46 43 51',
        ['M36 37 C54 37 54 7 36 7 C17 7 17 37 36 37 Z',
         'M36 78 C57 78 57 45 36 45 C15 45 15 78 36 78 Z'])
    yield '9', face(
        'M52 43 C25 57 0 46 0 23 C0 -13 71 -12 71 41 C71 75 54 85 31 85 '
        'C-1 85 -3 53 14 53 C26 53 29 67 20 74 Q53 85 52 43 Z',
        'M68 15 C98 73 54 99 17 87 M27 54 Q37 55 46 51 '
        'M29 60 Q34 66 30 71 M26 30 Q21 10 40 13',
        ['M52 34 Q52 7 35 7 Q19 7 19 23 C19 42 37 45 52 34 Z'])
    yield '0', face(
        'M36 -1 C84 -1 84 85 36 85 C-12 85 -12 -1 36 -1 Z',
        'M71 16 C91 67 60 107 16 84 M31 69 Q20 54 28 20 Q31 12 39 13',
        ['M36 7 C22 7 20 17 20 42 C20 67 22 77 36 77 '
         'C50 77 52 67 52 42 C52 17 50 7 36 7 Z'])


# Original pixel bounds in the unrotated 2,560 by 3,300 sheet.
WINDOWS = {
    'A': [601, 1337, 739, 1447],
    'B': [794, 1331, 919, 1440],
    'C': [979, 1325, 1077, 1435],
    'D': [1135, 1318, 1260, 1427],
    'E': [1320, 1310, 1437, 1421],
    'F': [1493, 1303, 1604, 1414],
    'G': [1663, 1297, 1784, 1408],
    'H': [1842, 1287, 1985, 1400],
    'I': [2043, 1281, 2129, 1391],
    'J': [2173, 1275, 2273, 1387],
    'K': [622, 1522, 768, 1631],
    'L': [822, 1517, 939, 1625],
    'M': [996, 1507, 1166, 1619],
    'N': [1224, 1501, 1362, 1611],
    'O': [1425, 1495, 1534, 1605],
    'P': [1593, 1487, 1720, 1596],
    'Q': [1780, 1480, 1888, 1609],
    'R': [1949, 1472, 2088, 1580],
    'S': [2148, 1465, 2250, 1574],
    'T': [593, 1705, 721, 1813],
    'U': [772, 1699, 914, 1809],
    'V': [967, 1691, 1111, 1800],
    'W': [1165, 1682, 1352, 1792],
    'X': [1410, 1675, 1552, 1785],
    'Y': [1602, 1667, 1744, 1775],
    'Z': [1802, 1661, 1899, 1769],
    '&': [1954, 1655, 2071, 1765],
    'Æ': [2121, 1645, 2292, 1757],
    'Œ': [604, 1895, 762, 2006],
    '.': [802, 1959, 846, 2003],
    ',': [894, 1958, 938, 2016],
    '’': [982, 1886, 1026, 1942],
    '-': [1079, 1916, 1137, 1958],
    ':': [1187, 1914, 1232, 1988],
    ';': [1278, 1912, 1324, 2001],
    '!': [1368, 1873, 1416, 1981],
    '?': [1463, 1868, 1544, 1977],
    '$': [1588, 1857, 1682, 1975],
    '1': [1746, 1857, 1825, 1963],
    '2': [1892, 1849, 1981, 1958],
    '3': [2044, 1843, 2137, 1951],
    '4': [2193, 1839, 2299, 1944],
    '5': [835, 2074, 927, 2180],
    '6': [986, 2067, 1080, 2175],
    '7': [1142, 2061, 1235, 2167],
    '8': [1291, 2055, 1385, 2164],
    '9': [1443, 2050, 1537, 2157],
    '0': [1596, 2043, 1690, 2151],
}
SHEET = 'reference/us-design-patent-D12796-native-sheet-1.png'
METRICS = dict(cap_height=672, x_height=672, ascent=815, descent=-265,
               win_ascent=815, win_descent=265, line_gap=50)
ALIASES = {c.lower(): c for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZÆŒ'} | {"'": '’'}


def outlines():
    result = {' ': dict(path='', advance_width=325)}
    windows = {}
    for ch, shape in letters():
        left, _, right, _ = shape.bounds
        pad = (19 if ch in 'COQSGÆŒ' else 36 if ch in '$!1’.,:;-' else
               24 if ch in 'ADJTVWXY02356789' else 28)
        pen = SVGPathPen(None)
        shape.draw(TransformPen(ExtremaPen(pen), (8, 0, 0, -8, pad-8*left, 672)))
        result[ch] = dict(path=pen.getCommands(), advance_width=round(8*(right-left))+2*pad,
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
        ('TÆ VÆ WÆ YÆ', -90), ('TŒ', -29), ('VŒ WŒ YŒ', -40),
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
