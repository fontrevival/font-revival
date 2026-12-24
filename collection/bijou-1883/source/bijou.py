"""Herman Ihlenburg's Bijou.

The design plane runs from the cap at 0 to the baseline at 200.
The main short strokes start at 122. The spacing at either side
is independent of the thin overhanging bars.
"""
import pathops
from fontTools.pens.roundingPen import RoundingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path

SCALE = 6
METRICS = dict(units_per_em=1920, cap_height=1200, x_height=468, ascent=1550,
               descent=-648, win_ascent=1550, win_descent=648, line_gap=46)


def ink(d):
    u = pathops.Path()
    parse_path(d, u.getPen())
    return u


def pen(d, thickness=2.55):
    u = ink(d)
    u.stroke(thickness, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 5)
    u.convertConicsToQuads(.035)
    u.simplify()
    return u


def move(p, x=0, y=0):
    return p.transform(1, 0, 0, 1, x, y)


def reflect(p, x):
    return p.transform(-1, 0, 0, 1, x, 0)


def invert(p, y=0):
    return p.transform(1, 0, 0, -1, 0, y)


def combine(*pieces):
    u = pathops.Path()
    for s in pieces:
        u = pathops.op(u, s, pathops.PathOp.UNION)
    return u


def dot(x, y, r, h=None):
    h = h or r
    b, c = .55228475*r, .55228475*h
    p = ink(f'M{-r} 0C{-r} {-c} {-b} {-h} 0 {-h}C{b} {-h} {r} {-c} {r} 0'
            f'C{r} {c} {b} {h} 0 {h}C{-b} {h} {-r} {c} {-r} 0Z')
    return move(p, x, y)


def rule(x, y, a, b):
    return ink(f'M{x} {y} H{a} V{b} H{x}Z')


def foot(x=0, y=200, l=27, r=27):
    return move(ink(f'M{-l} 0V-2.25 C-6.2 -2.6 -5.6 -3.4 -5.6 -17H5.6'
                    f'C5.6 -3.4 6.2 -2.6 {r} -2.25V0Z'), x, y)


def stem(x, y=122, end=200, head=True, base=True):
    parts = [rule(x-5.6, y+2, x+5.6, end-2)]
    if head:
        parts.append(invert(foot(x, 0), y))
    if base:
        parts.append(foot(x, end))
    return combine(*parts)


def side(x=0, y=122, end=200, base=True):
    # Only the outward half of a serif faces the margin of a bowl.
    cut = rule(x+5.6, y-1, x+32, y+24)
    return pathops.op(stem(x, y, end, base=base), cut, pathops.PathOp.DIFFERENCE)


def rising(x, y=10, end=200, base=True):
    p = move(ink('M5.6 0V33H-5.6 V20 Q-5.6 12 -11 14 L-21 18 L-22 15 Z'), x, y)
    return combine(p, stem(x, y+17, end, False, base))


def classified(table, key, *parts, bearings=(7, 7)):
    p = combine(*parts)
    x, _, X, _ = p.bounds
    l, r = bearings
    table[key] = round(X-x+l+r), move(p, l-x)


def slants():
    # The two fine strokes finish inside the printed rim at both ends.
    return pen('M15 188 L61 131 M22 193 L68 136', 2.45)


def bowl():
    ring = pathops.op(dot(42, 161, 42, 41.4), dot(42, 161, 31.8, 33.6),
                      pathops.PathOp.DIFFERENCE)
    return combine(ring, slants())


def eye():
    return combine(
        ink('M79 135 Q64 119 40 119 C-16 118 -14 203 40 203 C66 203 85 190 92 173'
            'L89 171 C80 187 63 194 43 194 C.3 194 1.2 126 39 126 Q57 126 69 144Z'),
        pen('M16 187L64 133 M22 192L70 136', 2.5))


def downstroke(x=0):
    return move(ink('M-1 151C3 130 19 119 36 119C110 118 92 258 1 269L.4 266.4'
                    'C81 247 89 127 36 127C19 127 6 138 2 154Z'), x)


def low():
    table = {}

    def add(c, *parts, bearings=(7, 7)):
        classified(table, c, *parts, bearings=bearings)

    left = side(0)
    small_o = bowl()
    add('o', small_o)
    add('a', small_o, reflect(side(base=False), 79), rule(73.4, 180, 84.6, 200), reflect(invert(side(base=False), 322), 79))
    add('b', rising(0, base=False), invert(side(base=False), 322), move(small_o, -4))
    add('d', small_o, rising(79, base=False), reflect(invert(side(base=False), 322), 79))
    add('e', eye())
    add('œ', small_o, move(eye(), 72))
    add('c', ink('M77 124Q72 133 58 124 C-20 94 -19 220 56 201 Q83 195 93 171'
                 'L90 170 C44 224 -13 176 20 136 Q38 117 65 139 L57 155 L60 156 L80 125Z'))
    add('g', small_o,
        ink('M74 157V122H104V125 Q85 125 85 137V268'
            'L70 284 C35 237 -21 253 -14 272 Q-7 289 5 279 L7 282'
            'C-12 297 -32 270 -10 256 Q28 232 74 268Z'),
        pen('M4 281 C22 265 -8 258 -.7 274'))
    add('h', rising(0), downstroke())
    add('i', stem(0), dot(0, 49, 9.7))
    add('j', dot(0, 49, 9.7), invert(foot(0, 0), 122),
        ink('M-5.6 137H5.6V251 C5.6 303 -46 289 -46 264'
            'C-46 234 -7 243 -14 264 L-17 263 Q-16 250 -26 250'
            'C-51 250 -38 295 -13 273 Q-5.6 267 -5.6 251Z'))
    add('k', rising(0), ink('M0 175L51 134Q60 124 42 124V122H96V124Q77 124 66 134'
                           'L2 184Z'),
        ink('M26 156L39 146 C93 173 99 262 0 270 L0 267 C88 255 71 178 26 156Z'))
    add('l', rising(0))
    add('n', left, downstroke())
    add('m', left,
        ink('M0 153C4 105 71 109 71 153V189H59.8V154 C59.8 115 8 122 2 157Z'),
        foot(65.4), downstroke(65.4))
    add('p', side(0, end=283), move(small_o, -4))
    add('q', small_o, reflect(side(0, end=283), 79))
    add('r', left, ink('M0 153C7 111 58 112 61 140Q62 158 45 160L44 157'
                       'C65 153 56 126 34 127Q10 127 3 155Z'),
        pen('M45 158.5 C27 162 26 138 41 139 C53 140 47 151 44 148'))
    return table


def crossbar(x1, x2, y=99):
    # The hairline and the small upward turn form one open stroke.
    tip = pen('M-2 0 C26 1 16 -33 1 -24 C-11 -16 2 -6 6 -12 Q8 -15 5 -16', 2.65)
    return combine(rule(x1, y-1.45, x2+.6, y+1.45), move(tip, x2, y))


def long_arm():
    return combine(
        ink('M-5.6 27 C-5.6 -8 43 -7 52 19 Q57 35 46 45 L44 43'
            'C59 19 27 0 12 13 Q5.6 17 5.6 29 Z'),
        pen('M45 44 C31 59 5 39 22 23 C35 11 52 35 34 36 C29 36 27 30 31 29'),
        stem(0, 23, 283, False))


def t_arm():
    return combine(
        ink('M-28 68L22 36L23 38Q5.6 51 5.6 58V74H-5.6V68'
            'Q-5.6 58 -13 63L-27 71Z'),
        stem(0, 66, 200, False))


def hooks():
    table = {}

    def add(c, *parts):
        classified(table, c, *parts)

    add('s', ink('M88 119L91 120L78 142L76 142 C64 124 16 122 17 140'
                 'C17 162 93 133 93 173 C93 209 18 216 0 171 L3 170'
                 'C23 202 83 198 83 175 C83 151 7 181 7 141 C7 117 50 115 75 124'
                 'Q84 127 88 119Z'))
    add('u', invert(foot(0, 0), 122), reflect(invert(side(base=False), 322), 61),
        move(stem(0, base=False), 61),
        ink('M-5.6 130H5.6V173 C5.6 205 55.4 190 55.4 173 L58 175'
            'Q57 201 21 202 Q-5.6 202 -5.6 176Z'))
    stem_v = ink('M-22 122H26V124Q6 125 8 132 Q18 166 32 196H18'
                 'Q6 170 -5 136Q-8 125 -22 124Z')
    tail = combine(
        ink('M19 197C43 159 74 86 65 61 C57 22 3 27 1 55 L-2 55'
            'C-2 13 73 11 77 64 Q80 106 32 197Z'),
        pen('M-.5 55C-1 93 58 88 50 53C45 32 14 38 17 56 C18 70 36 69 34 58'
            'Q33 55 30 58'),
        ink('M15 192H34Q32 197 48 198V200H-2V198Q14 198 15 192Z'))
    add('v', stem_v, tail)
    add('w', stem_v, move(stem_v, 64), move(tail, 64),
        ink('M27 197 Q54 152 54 134 Q54 124 44 124V122H68L52 160L37 197Z'),
        ink('M4 200V197Q21 198 18 194H38Q39 197 54 197V200Z'))
    diag = ink('M0 122H54V124Q34 124 40 133L91.5 189 Q99 197 117 198V200H61V198'
               'Q83 198 77 190L25.5 135 Q17 124 0 124Z')
    add('x', diag, reflect(diag, 117))
    add('y', stem_v,
        ink('M61 122H111V124 Q92 125 88 137 L52 237 C27 307 -42 297 -39 253'
            'L-36 253 C-34 285 22 288 41 233 L75 135Q79 125 61 124Z'),
        ink('M18 196Q40 209 60 190L61 181Q44 208 26 181L16 188Z'),
        pen('M-37.5 253 C-34 221 17 220 16 252 C15 276 -21 273 -20 251'
            'C-19 238 -1 237 0 249 Q0 258 -7 255'))
    add('z', ink('M8 122H88V126L42 166 C108 154 131 282 -1 284V281'
                 'C114 273 87 130 0 194L66 132H22Q11 132 10 146H8Z'))
    for key, main, x, advance in [('f', long_arm(), 34, 96), ('t', t_arm(), 34, 68)]:
        table[key] = advance, move(combine(main, rule(-24, 97.55, 24, 100.45)), x)
        for suffix, lo, hi in [('left', -116, 24), ('right', -24, 95),
                               ('long', -116, 95), ('i', -24, 62), ('both', -116, 62)]:
            if key == 'f' and hi == 62:
                hi = 88
            bar = crossbar(lo, hi) if hi > 24 else rule(lo, 97.55, hi, 100.45)
            table[key+'.'+suffix] = advance, move(combine(main, bar), x)
    return table


def double_bar(x, end, y=94):
    return combine(rule(x, y, end, y+2.6), rule(x, y+10, end, y+12.3))


def round_cap():
    return ink('M80 -2 C20 -2 0 35 0 98C0 168 18 203 80 203'
               'C136 203 160 166 160 100 C160 36 138 -2 80 -2Z'
               'M80 8 C132 8 148 42 148 101 C148 157 132 193 80 193'
               'C26 193 12 157 12 98 C12 40 29 8 80 8 Z')


def first():
    table = {}

    def add(c, *parts):
        classified(table, c, *parts, bearings=(9, 9))

    def top_a(x):
        return combine(rule(x-106, 0, x+5.6, 10), stem(x, -2, 200, False),
                       rule(x-92 if x==210 else x-99, 112, x, 114.6),
                       rule(x-92 if x==210 else x-104, 122, x, 124.3))

    add('A', top_a(210),
        ink('M160 7 L172 7 L103 164 Q87 204 46 204 C16 204 1 189 1 164 L4 164'
            'C4 206 70 214 91 162Z'),
        pen('M2.5 164 C3 120 64 120 65 158 C66 191 14 189 21 157'
            'C25 141 52 141 49 159 Q47 167 42 166'))
    add('A.deep', top_a(172),
        ink('M122 7 H134 L21 222 C-7 277 75 303 93 256 L96 256'
            'C75 314 -27 287 10 215Z'),
        pen('M94.5 256 C110 211 46 194 33 232 C21 267 74 278 76 243'
            'C77 222 44 224 51 243 Q54 249 59 246'))
    add('B',
        ink('M0 24C47 12 115 -31 148 25 Q177 75 93 95L76 94'
            'C167 69 153 7 99 10 Q76 10 1 28Z'),
        ink('M13 22L31 15V241 Q31 274 2 283L1 280 Q19 274 19 242V37Q19 25 13 26Z'),
        ink('M46 106C199 37 211 202 112 203 C76 203 54 183 54 153 L57 153'
            'C59 207 162 209 162 146 C162 108 126 83 47 109Z'),
        pen('M55.5 153 C55 103 136 105 134 147 C132 186 72 174 86 142'
            'C93 125 119 139 107 149'))
    add('C',
        ink('M141 -1 V67 H138 C135 -13 12 -19 12 98 C12 211 128 218 140 147 H143'
            'V202 H140 Q140 192 120 197 C44 223 0 176 0 98 C0 23 38 -19 118 4'
            'Q135 10 138 -1Z'),
        pen('M15 62 C8 155 109 137 89 87 C80 62 44 74 51 98 Q57 113 70 101'))
    add('D',
        ink('M0 30C76 -11 156 -36 164 87 C174 204 110 218 70 194'
            'Q49 181 51 151H54 C60 209 157 213 152 96C147 -8 99 -5 1 33Z'),
        ink('M11 27L38 16 V192 H26 V37Q26 21 11 32Z'),
        foot(32),
        pen('M52.5 151 C55 100 128 92 127 148 C126 190 64 188 75 146'
            'C79 131 105 126 104 145 Q104 155 96 155'))
    common = combine(rule(30, 1, 42, 192), foot(36, 200, 35, 36),
                     ink('M0 0H154V11H52Q42 11 42 27H30Q30 3 0 3Z'))
    add('E', common, double_bar(39, 111),
        ink('M154 8V34H151Q150 11 119 11Z'),
        ink('M37 189 H143 C141 150 102 118 110 91L113 91 C116 125 158 150 157 200'
            'H34Z'),
        pen('M111.5 91 C118 52 173 64 164 97 C158 120 126 112 130 92Q134 80 143 88'))
    add('F', common, rule(38, 94, 116, 96.6), rule(38, 104, 111, 106.3),
        ink('M142 9 L154 6C152 87 87 101 107 150L104 151'
            'C79 111 144 71 142 9Z'),
        pen('M105.5 150 C118 187 176 176 167 136 C163 116 132 116 128 137'
            'C125 151 141 158 148 145'))
    add('G',
        ink('M137 0H140V69H137 C134 -4 12 -26 12 103 C12 223 134 208 134 158'
            'L139 168 C120 227 0 216 0 106 C0 31 40 -22 119 5Q136 11 137 0Z'),
        ink('M167 89V92 Q145 92 145 106V202H142 Q140 171 132 169L133 100'
            'H81Q59 100 51 119H48 Q54 89 87 89Z'),
        pen('M49.5 117 C25 168 110 182 101 132 C96 111 65 128 78 141 Q82 144 86 138'))
    return table


def second():
    table = {}

    def add(c, *parts):
        classified(table, c, *parts, bearings=(9, 9))

    add('H', stem(0, 0, 283), stem(130, -7, 200, False),
        double_bar(3, 127, 86),
        ink('M135.6 1 C135.6 -63 72 -70 51 -35 L54 -34'
            'C79 -62 124.4 -45 124.4 -4L124.4 18H135.6Z'),
        pen('M52 -34 C28 12 96 34 105 -7C110 -32 80 -45 69 -24 C62 -11 84 1 84 -13'))
    add('I', stem(0, 0), foot(0, 200, 33, 33), invert(foot(0, 0, 33, 33)))
    add('J', invert(foot(0, 0, 23, 23)),
        ink('M-5.6 6H5.6V217 C5.6 304 -75 303 -93 263L-90 262'
            'C-72 290 -5.6 292 -5.6 219Z'),
        pen('M-91 263 C-105 223 -52 203 -42 237 C-36 258 -68 265 -71 246'
            'Q-71 235 -60 238'))
    add('K', stem(0, 0),
        ink('M-3 136L91 16Q100 2 81 2V0H139V2 Q116 2 106 14 L-3 153Z'),
        ink('M47 85L55 75 C138 123 138 245 54 277L53 274 C125 236 129 140 47 85Z'))
    add('L', stem(0, 0),
        ink('M0 188H112C111 141 82 115 79 96L82 95C88 122 125 137 125 200H0Z'),
        pen('M80.5 96 C72 43 139 50 128 83C121 109 93 97 99 80 Q102 72 111 77'))
    add('M',
        ink('M48 0H129L161 119L190 0H254V3 Q230 3 234 17L273 191'
            'Q275 197 296 197 V200H229V197Q266 197 260 183 L222 10H200'
            'L161 154L119 10H97L54 196 C34 278 95 301 134 257L137 258'
            'C99 311 20 285 43 191L84 12 Q89 3 48 3Z'),
        pen('M135.5 257 C177 193 69 161 73 232 C76 268 127 257 117 229'
            'Q110 212 99 222 Q94 229 101 233'))
    round_m = combine(
        side(0, 0), stem(113, 52, 200, False),
        ink('M1 58C15 -32 119 -14 118.6 60H107.4C107.4 -7 16 -11 5 68Z'),
        ink('M111 53 C140 -47 263 -13 250 119 Q245 208 159 261L157 258'
            'C274 175 254 7 175 7 Q130 7 118 65Z'),
        pen('M46 123 L56 95 H169 L176 78 M52 106H165L169 95'))
    add('M.round', round_m)
    add('N', side(0, 0), double_bar(3, 134),
        ink('M0 62 C8 -7 82 -17 116 17 C165 67 136 234 25 265L24 262'
            'C133 227 176 7 64 7 Q19 7 3 69Z'))
    add('O', round_cap(),
        pen('M100 267 C87 254 115 235 122 261 C135 308 23 296 56 225'
            'C80 175 117 151 141 130 M140 52 C155 118 85 160 53 125 C20 87 79 45 99 88'
            'C112 116 74 126 70 102 Q70 93 79 94'))
    return table


def upper_loop():
    return combine(
        ink('M-31 22C26 11 52 -13 100 3 C168 25 144 113 83 113'
            'Q29 113 27 73 H30 C36 114 117 121 125 66 C133 6 74 -5 -30 25Z'),
        pen('M28.5 73C25 27 93 19 98 66 C102 98 51 103 53 72'
            'Q54 49 75 58 Q82 62 77 69'))


def third():
    table = {}

    def add(c, *parts):
        classified(table, c, *parts, bearings=(9, 9))

    add('P', upper_loop(), ink('M-5.6 17L5.6 13V277H-5.6Z'), foot(0, 283, 34, 34),
        pen('M110 104 C69 124 23 168 55 219 C85 267 156 215 117 172'
            'C94 148 63 170 75 194 Q83 209 94 203 C106 198 101 181 91 184'))
    add('Q', round_cap(),
        ink('M74 160H85V247 C85 289 128 294 144 265 L147 266'
            'C130 307 74 293 74 246Z'),
        pen('M145.5 266 C157 231 109 223 108 251 C108 271 134 270 131 252 Q128 247 122 251'))
    add('R', upper_loop(), ink('M-5.6 17L5.6 13V195H-5.6Z'), foot(),
        ink('M78 110L91 105L120 209 Q129 240 143 248L142 251'
            'Q119 245 110 220Z'))
    add('S', ink('M154 -2V63 H151 C147 -4 33 -10 22 39'
                 'C9 103 169 48 169 133C169 226 0 228 0 143H3'
                 'C12 216 158 209 158 137C158 66 10 118 10 44'
                 'C10 2 66 -13 127 6 Q147 13 151 -2Z'),
        pen('M1.5 143 C4 72 117 81 93 148 C79 190 12 153 47 122'
            'C61 109 83 129 72 140 Q66 145 63 138'))
    wing = combine(
        ink('M0 0 H90V10H13C13 41 53 80 44 107L41 107C46 81 -3 48 0 0Z'),
        pen('M42.5 107 C32 138 -5 116 12 98 Q25 86 31 103 Q31 108 26 106'))
    add('T', wing, reflect(wing, 168), stem(84, 4, 283, False))
    add('U', ink('M130 1 V123 C127 210 -7 230 12 78 Q19 22 64 11'
                 'L64 7 Q13 3 2 73 C-22 231 108 227 132 165V200H162V197'
                 'Q141 197 141 186V13 Q141 3 161 3V1Z'),
        ink('M35 18 C74 -20 117 7 108 42L105 42 Q106 3 62 11L38 20Z'),
        pen('M106.5 42 C93 86 32 65 50 34 C63 9 96 30 81 46 Q75 53 69 45'))
    return table


def last():
    table = {}

    def add(c, *parts):
        classified(table, c, *parts, bearings=(9, 9))

    add('V', ink('M0 0H65V3 Q34 2 38 17 C44 66 58 140 86 188'
                 'C121 127 159 53 155 10 C151 -37 97 -52 75 -14L72 -15'
                 'C89 -65 162 -50 166 9C170 60 113 153 98 186'
                 'Q95 197 121 197V200H50V197Q76 197 72 187'
                 'C53 145 33 66 25 16Q23 3 0 3Z'),
        pen('M73.5 -15 C57 33 132 43 132 -2C132 -27 99 -37 94 -14'
            'C89 3 109 8 111 -1Q113 -9 106 -9'))
    wing = ink('M0 0H62V3Q34 3 37 19Q54 140 85 191'
               'Q125 121 125 49V21 Q125 3 102 3V0H132V96'
               'Q126 149 97 190Q94 197 118 197V200H52V197Q76 197 70 187'
               'Q45 139 25 18Q22 3 0 3Z')
    add('W', wing, reflect(wing, 261), double_bar(43, 218, 82))
    add('X', ink('M18 0H77V3Q51 3 57 13L161 186 Q166 197 184 197V200H127V197'
                 'Q154 197 146 185L42 14Q34 3 18 3Z'),
        ink('M131 0H188V3 Q171 3 161 18L57 164 C15 217 1 252 18 274L16 276'
            'C-12 248 11 204 46 158L149 15Q157 3 131 3Z'),
        pen('M17 275 C49 304 85 263 63 240 C44 219 24 250 40 259Q50 263 50 253'))
    add('Y', ink('M19 0H75V3Q49 3 53 14L94 177L150 19Q155 3 134 3V0H187V3'
                 'Q167 2 159 27L90 225C69 297 14 303 0 268L3 267'
                 'C17 294 65 275 78 223L87 198 L40 14Q36 3 19 3Z'),
        pen('M1.5 268 C-13 227 42 218 44 248 C45 267 15 271 17 249Q19 243 26 245'))
    add('Z', ink('M30 0 H148L19 189 H122Q145 189 146 167H149V200H0'
                 'L127 11H48Q33 11 32 29H29Z'), double_bar(44, 105, 94))
    return table


def figures():
    table = {}

    def add(c, *parts):
        classified(table, c, *parts, bearings=(8, 8))

    add('0',
        ink('M55 27 C-18 27 -19 203 55 203C130 203 128 27 55 27Z'
            'M55 31 C114 31 113 199 55 199C-2 199 -4 31 55 31Z'),
        pen('M14 65 C1 97 28 142 69 116 M80 93 C67 65 35 78 38 99'
            'C41 117 69 113 61 95'))
    add('1', foot(0), ink('M-5.6 44L5.6 27V197H-5.6Z'),
        pen('M4 30C-55 82 -49 125 -25 121C-4 117 -19 82 -30 101Q-33 108 -27 108'))
    add('2',
        ink('M0 73C-2 14 106 7 106 76C106 127 29 133 7 190L3 190'
            'C16 140 94 123 94 78C94 23 8 17 3 74Z'),
        pen('M1.5 73 C2 122 79 126 75 74 C72 40 23 43 27 72C29 88 51 87 50 74'),
        ink('M5 187 Q38 174 87 191L103 168L106 170L88 204Q34 187 0 204Z'))
    add('3',
        ink('M26 30 H114L55 89 Q114 87 115 142C116 217 -2 224 1 154L4 154'
            'C5 212 103 206 103 141 Q103 82 27 106 L93 42H38Q25 42 20 63H17Z'),
        pen('M2.5 154 C5 107 69 104 74 146 C78 190 19 189 30 155'
            'C34 145 44 143 50 149'))
    add('4',
        ink('M-1 150C39 103 64 62 46 40Q31 26 13 39L11 37'
            'C44 6 91 50 45 104L14 144 H116V154H-3Z'),
        pen('M12 38C-3 51 4 74 24 72C43 70 38 41 20 49Q13 52 18 60'),
        ink('M82 74L93 60V192H82Z'), foot(87.5, 200, 27, 26))
    add('5', ink('M39 30H112L106 42H39L25 94 C47 70 114 72 117 139'
                 'C120 215 3 228 0 156L3 156C9 211 105 206 105 139'
                 'C105 76 50 76 19 105Z'),
        pen('M1.5 156C-2 107 63 99 73 137C83 179 25 193 26 158Q27 136 46 143Q51 145 50 149'))
    add('6',
        ink('M92 29C1 53 -11 198 51 199C121 201 107 65 55 88L54 85'
            'C137 54 133 206 51 203C-28 202 -14 45 91 26Z'),
        pen('M55 86 C21 98 24 148 55 147C83 146 82 107 59 110 Q43 111 48 126Q52 132 60 128'))
    add('7',
        ink('M16 30H108L60 152Q41 197 72 197V200H7V197'
            'Q24 197 50 155L97 42H15L7 66H4Z'),
        pen('M6 62 C-11 111 58 119 47 79 C42 61 12 69 18 86 Q23 96 32 86'))
    add('8',
        ink('M0 65C17 11 92 13 107 65 L96 71 C87 23 26 18 6 62Z'),
        ink('M0 65C35 80 105 111 101 158C97 210 10 211 2 161 L-1 161'
            'C4 218 110 217 112 156C114 111 49 78 3 57Z'),
        pen('M1 162C-7 114 63 77 104 65 M27 193 C83 211 85 132 52 146'
            'C37 152 37 177 55 171'))
    add('9',
        ink('M14 257C110 212 138 29 55 31C-3 32 -6 162 48 163 L48 166'
            'C-18 165 -17 26 55 27C152 28 124 219 15 260Z'),
        pen('M48 164.5 C90 163 96 90 59 83 C21 76 20 136 47 134 C67 133 69 111 58 105'))
    return table


def separator():
    # Eight rays on the same axes as the separately issued word ornament.
    from math import cos, radians, sin
    parts = []
    dimensions = [(3.28, 24, 5.2), (2.8, 21.85, 5.3),
                  (2.57, 18.55, 4.6), (2.9, 21.6, 5.3)]
    for i in range(8):
        w, r, g = dimensions[i % 4]
        ray = ink(f'M0 {-g} C{-w*.23} {-g} {-w} {-r*.83} {-w} {-r+1.13}'
                  f'Q{-w} {-r} 0 {-r} Q{w} {-r} {w} {-r+1.13}'
                  f'C{w} {-r*.83} {w*.23} {-g} 0 {-g}Z')
        angle = radians(i*45)
        a, b = 1.75*cos(angle), 1.75*sin(angle)
        parts.append(ray.transform(a, b, -b, a, 0, 161))
    return combine(*parts)


def marks():
    table = {}
    full = dot(0, 189, 8.1, 12.5)
    comma = combine(
        dot(0, 189, 8.1, 12.5),
        ink('M3 190H8C10 215 -2 245 -16 257 L-18 255 Q6 223 3 190Z'))
    single = move(comma, 0, -155)
    classified(table, '.', full, bearings=(11, 11))
    classified(table, ',', comma, bearings=(7, 12))
    classified(table, ':', full, move(full, 0, -61), bearings=(16, 16))
    classified(table, ';', comma, move(full, 0, -61), bearings=(10, 14))
    for c in ["'", "’"]:
        classified(table, c, single, bearings=(7, 10))
    classified(table, '-', ink('M5 145H46L41 153H0Z M0 164H41L36 172H-5Z'))
    classified(table, '·', dot(0, 161, 8.15, 9.6), bearings=(37, 37))
    classified(table, '✳', separator(), bearings=(18, 18))
    return table


def connected():
    # The common bar joins the stems. The ordinary bowls remain clear of it.
    table = {}
    f, t = long_arm(), t_arm()
    h = combine(rising(0), downstroke())
    for name, a, b, distance, width in [('f_f', f, f, 64, 160),
                                         ('f_t', f, t, 64, 132),
                                         ('t_t', t, t, 62, 130),
                                         ('t_h', t, h, 62, 185)]:
        both = combine(move(a, 34), move(b, 34+distance))
        end = 147 if name == 't_h' else distance+58
        cross = crossbar(10, end) if name == 't_h' else rule(10, 97.55, end, 100.45)
        table[name] = width, combine(both, cross)
        if name.startswith('t'):
            table[name+'.right'] = width, combine(both, crossbar(10, width+60))
        if name == 't_h':
            table[name+'.left'] = width, combine(both, crossbar(-82, end))
            table[name+'.long'] = width, combine(both, crossbar(-82, width+60))
    # Invitations. Both stems take one bar over the a, between i and io.
    a_width, middle = low()['a']
    end = 136 + a_width
    table['t_a_t'] = end, combine(
        move(t, 34), move(middle, 68), move(t, end-34), crossbar(-51, end+124))
    table['h.bar'] = 123, combine(move(h, 34), crossbar(7, 151))
    return table


def forms():
    return low() | hooks() | first() | second() | third() | last() | figures() | marks() | connected()


def drawings():
    encoded = {' ': dict(advance_width=540, path='')}
    extra = {}
    for key, (width, path) in forms().items():
        outline = SVGPathPen(None)
        grid = RoundingPen(outline, roundFunc=lambda v: round(v * 64) / 64)
        path.draw(TransformPen(grid, (SCALE, 0, 0, -SCALE, 0, SCALE * 200)))
        table = encoded if len(key) == 1 else extra
        table[key] = dict(advance_width=width * SCALE, path=outline.getCommands(),
                          preserve_coordinates=True, preserve_commands=True)
    return encoded, extra


def master(family, output):
    import trace_specimen as tracing
    regular, extra = drawings()
    features = (family / 'source' / 'features.fea').read_text(encoding='utf-8')
    tracing.assemble(family, regular, {}, output, features, METRICS, extra)


if __name__ == '__main__':
    import argparse
    import sys
    from pathlib import Path
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--potrace', help=argparse.SUPPRESS)
    family = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(family.parents[1] / 'scripts'))
    master(family, parser.parse_args().output)
