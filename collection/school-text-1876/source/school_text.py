"""School Text, Herman Ihlenburg, 1876.

Study grid with y downwards. The cap line is at zero, short letters begin
at 69, the baseline is 200. Draw the engraved shade as a separate line.
"""
import pathops
from fontTools.pens.roundingPen import RoundingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path

SCALE = 6
METRICS = dict(units_per_em=1920, cap_height=1200, x_height=786, ascent=1480,
               descent=-540, win_ascent=1480, win_descent=540, line_gap=54)


def ink(d):
    u = pathops.Path()
    parse_path(d, u.getPen())
    return u


def pen(d, thickness=2.35):
    u = ink(d)
    u.stroke(thickness, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 5)
    u.convertConicsToQuads(.035)
    u.simplify()
    return u


def move(p, x=0, y=0):
    return p.transform(1, 0, 0, 1, x, y)


def flip(p, x):
    return p.transform(-1, 0, 0, 1, x, 0)


def together(*pieces):
    u = pathops.Path()
    for s in pieces:
        u = pathops.op(u, s, pathops.PathOp.UNION)
    v = pathops.Path()
    for c in u.contours:
        if c.area > 3.5:
            v.addPath(c)
    return v


def dot(x, y, r, h=None):
    h = h or r
    b, c = .55228475*r, .55228475*h
    p = ink(f'M{-r} 0C{-r} {-c} {-b} {-h} 0 {-h}C{b} {-h} {r} {-c} {r} 0'
            f'C{r} {c} {b} {h} 0 {h}C{-b} {h} {-r} {c} {-r} 0Z')
    return move(p, x, y)


def stem(x=0, y=91, low=182):
    return ink(f'M{x} {y}h20V{low}h-20Z')


def head(x=0):
    return move(ink('M-10 85Q3 82 9 68Q15 81 34 85Q30 95 20 96V111H0V100Q0 87 -15 85Z'), x)


def diamond(x=0):
    return move(ink('M-14 85Q3 82 9 68Q15 81 34 85Q30 95 20 96H1Q0 87 -14 85Z'), x)


def shoulder(x=0, end=175):
    if end == 168:
        end = 163
    return move(pen(f'M44 94Q42 102 31 105V{end}'), x)


def foot(x=0):
    return move(ink('M0 165H20V172Q20 177 29 180Q14 186 11 201Q4 188 -10 185Q-9 176 0 175Z'), x)


def shaded_foot(x=0):
    return move(pen('M29 180Q35 181 36 192Q21 196 16 217'), x)


def entry():
    return together(lead(), ink('M6 75L9 68Q15 81 34 85Q30 95 20 96H6Z'))


def lead(x=0):
    # Inward hook at the beginning of i, n, m, u and r.
    return move(together(
        ink('M9 69C3 83 -19 83 -19 99C-19 86 0 88 0 101H20V87Q18 76 9 69Z'),
        pen('M-17 93C-25 112 -6 114 -9 103M-17 111Q-11 119 -1 112'),
        dot(-10.5, 103, 4.15)), x)


def spur(x=0):
    return move(together(
        ink('M0 161H20C19 185 38 186 40 173C44 188 22 189 15 201Q0 196 0 176Z'),
        pen('M28 172C24 163 37 160 40 173Q40 164 45 170C55 186 31 197 19 216'),
        dot(28.8, 172.2, 4.3)), x)


def high(x=0):
    return move(together(
        ink('M0 44Q0 26 -11 20Q-3 20 5 29Q15 -1 34 6Q20 6 20 36V179H0Z'),
        pen('M30 6C56 1 50 26 36 18M49 11C58 23 55 38 31 29V64'),
        dot(36.6, 17.9, 3.5)), x)


def dot_i(x=0):
    return move(together(dot(9, 29, 11.8, 15.5),
                         pen('M11 14C32 11 37 51 15 55Q2 56 2 41')), x)


def small():
    result = {}

    def put(c, *parts):
        result[c] = together(*parts)

    # Left stems are located at x = 0. Shared strokes keep the counter
    # sizes and the distance to the thin shade constant across the row.
    put('i', dot_i(), entry(), stem(), foot(), shoulder(0, 158),
        pen('M31 158C45 169 39 187 27 191Q16 199 12 214M16 176'
            'C31 189 39 171 33 167Q28 162 26 170'), dot(27, 171, 4))
    put('l', high(), foot(), pen('M31 61V163Q51 170 40 185C34 195 22 190 15 215'
                                 'M20 170Q30 183 36 171Q39 159 30 163'), dot(29, 164, 3.7))
    put('u', lead(), stem(), ink('M0 165Q1 176 -12 181Q6 188 12 201Q21 186 48 172V156Q20 196 20 165Z'),
        head(44), stem(44), spur(44), shoulder(44, 168),
        pen('M17 75Q31 80 31 106V179M17 216Q22 201 43 190'))

    def half(x):
        return move(together(lead(), stem(), foot(), shaded_foot(),
            ink('M16 79Q26 90 46 81L45 103C38 90 20 94 20 116H16Z'),
            pen('M14 73Q23 71 34 86M31 179V116Q31 101 47 106')), x)

    put('n', half(0), head(44), stem(44), spur(44), shoulder(44, 168))
    put('m', half(0), stem(44), head(44), foot(44), shaded_foot(44),
        ink('M60 81Q75 88 89 80V103Q69 89 64 113H60Z'),
        pen('M60 74Q70 71 79 86M75 181V114Q75 102 90 106'), head(88), stem(88), spur(88), shoulder(88, 168))

    bowl = ink('M-16 92Q34 92 53 68L55 92Q37 84 20 90V174Q27 185 44 184V171'
               'H64Q64 181 77 184C48 185 33 189 23 202Q8 185 -13 186Q-12 176 0 174V111Q0 96 -16 92Z')
    right = pen('M86 94Q84 103 75 105V160Q75 175 81 181M83 194Q49 193 32 216')
    put('o', bowl, head(44), stem(44), right, pen('M34 183Q31 180 31 170V104Q39 100 46 103'))
    put('t', stem(0, 81), foot(),
        ink('M-15 37Q12 38 30 12Q42 34 55 24Q54 36 37 46Q26 26 4 36Q20 43 20 81H0Q0 48 -15 37Z'
            'M-14 83H36V91H-14Z'),
        pen('M36 41V124M63 32Q63 45 48 54V119Q57 141 38 137Q29 131 36 124'
            'M32 131V166Q30 171 33 172'
            'M16 178C40 192 49 168 35 164C57 161 60 190 40 196Q18 202 15 216'),
        dot(35, 125, 4.6), dot(33, 169, 4))
    return result



def more():
    result = {}

    def put(c, *parts):
        result[c] = together(*parts)

    common = together(diamond(44), stem(44),
                      ink('M16 102Q34 87 49 81L50 97Q41 84 16 112Z'),
                      pen('M31 178V116Q32 101 45 103'))
    end = together(ink('M44 167H64Q65 182 78 184C48 185 34 190 20 201Q6 187 -13 185'
                       'Q-10 175 0 174V167H20V175Q28 184 44 184Z'),
                   pen('M87 94Q84 101 75 105V162Q75 173 81 181M84 194Q42 193 27 216'))
    put('b', high(), pen('M31 61V75'), common, end)

    put('h', high(), pen('M31 61V80'), common, foot(), shaded_foot(),
        ink('M44 169H64Q65 182 78 184C48 185 21 207 22 236Q17 208 43 191Z'),
        pen('M87 94Q84 101 75 105V162Q75 173 81 181M85 195C22 195 16 263 39 256'
            'C56 251 42 231 34 243M22 233C11 285 72 269 54 245Q48 238 42 241'),
        dot(36, 244, 5))
    put('k', high(), pen('M31 61V80'), foot(), shaded_foot(),
        head(44), stem(44, 90, 113),
        ink('M16 102Q34 87 49 81L50 97Q41 84 16 112Z'
            'M44 108H64L69 118Q43 120 28 131Q46 126 64 143V174H44V150Q43 134 18 136V133Q44 124 44 111Z'),
        pen('M31 125V116Q32 101 45 103M87 94Q84 101 75 105L80 126Q67 125 51 132'
            'M31 177V144Q44 143 44 152M64 144Q79 144 76 156L75 166'),
        spur(44))
    put('d', stem(0, 110), stem(44), end,
        ink('M-15 94Q10 97 29 78L32 80Q20 87 20 114H0Q-1 98 -15 94Z'
            'M0 20Q34 67 78 85Q74 95 64 96V114H44V93L0 53Z'),
        pen('M22 31L77 79M34 182V104Q35 98 45 97'))
    put('a', head(48), stem(48), shoulder(48, 168), spur(48),
        ink('M-9 136C-2 149 3 167 -7 182Q6 186 17 201Q29 185 48 175V167'
            'Q22 194 22 160V139Q5 144 -9 136Z'
            'M49 82V104C30 80 6 88 6 109C6 130 29 130 32 110C44 129 20 143 0 139'
            'Q33 140 34 119C30 130 -7 138 -7 111C-7 86 25 89 57 68Z'),
        pen('M9 140C45 143 40 118 32 111M30 124C6 104 45 83 52 110'
            'M34 178V147Q42 143 49 136M26 216Q30 200 47 194'))
    beak = ink('M-12 88Q31 87 50 68L54 90Q41 84 20 89V172Q22 192 46 180'
               'Q26 187 23 201Q8 186 -10 185Q-8 174 0 174V108Q0 92 -12 88Z')
    loop = together(ink('M19 172C35 192 60 176 53 163C66 180 26 188 23 201Q25 191 19 186Z'),
                    pen('M50 171C44 179 33 165 47 159C67 154 67 185 53 191'
                        'Q27 204 27 216'), dot(44, 169, 4.8))
    put('e', beak, loop, diamond(41),
        ink('M41 90C46 124 37 132 16 133V139Q63 133 61 92Z'),
        pen('M84 93Q79 104 72 105Q68 144 30 148V177M31 129V103Q36 99 43 105'))
    put('c', beak, loop, pen('M31 181V103Q38 97 56 106M80 83Q77 97 67 103V137'),
        ink('M22 87Q40 87 56 101Q59 90 73 79Q58 83 50 68Q38 83 22 87Z'), ink('M51 88H61Q58 111 60 128H57Z'))
    put('r', lead(), stem(), loop,
        ink('M0 168L20 164Q23 181 38 182Q27 188 23 201Q13 189 -12 186Q-9 174 0 174Z'
            'M13 101Q33 83 40 68Q44 90 63 78Q58 96 42 103Q29 88 18 106Z'),
        pen('M15 74Q27 80 28 89M31 158V113Q31 101 43 106V130'
            'M72 85Q69 96 55 108V142'))
    return result



def lower():
    result = {}

    def put(c, *parts):
        result[c] = together(*parts)

    put('f', stem(0, 81), foot(),
        ink('M-16 34Q17 29 29 10Q37 31 53 21Q50 33 37 42Q23 20 3 33Q20 49 20 84H0Q0 48 -16 34Z'
            'M-14 80H36V88H-14Z'),
        pen('M36 37V119M62 30Q62 42 47 53V112Q56 134 38 131Q29 124 36 119'
            'M32 128V163Q32 175 38 170M18 178C43 194 50 160 36 161C58 154 61 190 41 196Q19 202 15 216'),
        dot(35, 119, 4.3), dot(34, 167, 4.4))
    put('j', dot_i(), entry(), stem(), shoulder(0, 169),
        ink('M0 164Q2 177 -12 181Q5 186 11 198C23 213 25 244 5 250Q-15 251 -13 232'
            'C-23 261 23 271 30 236Q35 208 20 181L20 164Z'),
        pen('M31 168C62 218 30 286 -7 254M-14 240C-18 217 12 216 4 233'), dot(4, 234, 5.6))
    bowl = ink('M-16 92Q33 92 53 68L55 92Q37 84 20 90V167Q21 195 49 162V169Q22 189 16 201'
               'Q7 187 -13 186Q-12 176 0 174V111Q0 96 -16 92Z')
    inside = pen('M33 178Q31 176 31 163V105Q39 101 46 105M26 213Q30 200 44 192')
    put('g', bowl, head(44), stem(44), inside,
        ink('M44 165H64C63 201 83 204 73 225C65 245 31 236 21 254Q16 238 1 243'
            'Q13 236 18 230Q33 246 55 235C75 223 58 211 51 207Q44 201 44 190Z'),
        pen('M86 94Q84 102 75 105V176C75 202 94 202 85 229Q78 244 67 246'
            'M68 246Q28 252 25 269M11 239C-9 244 -9 268 6 268Q19 265 12 255'), dot(7, 255, 5.5))
    put('q', bowl, head(44), stem(44, 92, 231), inside,
        ink('M44 224H64Q64 241 75 241Q60 245 57 254L50 241Q43 240 35 247Q44 237 44 224Z'),
        pen('M86 94Q84 102 75 105V221Q75 230 80 236M81 246Q80 268 59 267Q51 264 54 253'))
    put('p', stem(), stem(45),
        ink('M0 113V93C-8 106 -28 97 -22 77Q-19 86 -11 79C3 66 21 82 20 102V116Z'
            'M15 102Q39 78 54 72L58 111Q44 79 18 116Z'
            'M0 163L20 167V225Q20 246 35 253Q17 251 11 237Q8 255 -10 258Q0 251 0 230Z'
            'M-18 188Q-10 165 5 174Q22 171 37 186L45 184V170H65Q64 182 77 187Q42 186 34 200'
            'Q20 178 8 184Q-6 177 -18 188Z'),
        head(45), pen('M-23 87Q-25 111 1 110M6 76Q16 76 29 88M-7 257C-27 253 -16 232 -8 244'
            'M-21 253C-12 282 21 263 23 254M-13 195Q-9 190 2 192M31 195V239Q32 254 40 262'
            'M31 177V118Q34 99 46 109M89 95Q87 103 76 106V159Q76 182 84 197Q50 194 40 215'), dot(-9, 245, 4.7))
    put('s',
        ink('M-14 87Q20 91 51 66Q64 86 75 77Q70 90 52 94Q37 81 20 87V126'
            'Q0 133 -12 148Q-11 135 0 131V105Q0 91 -14 87Z'),
        pen('M51 90V119M31 124V102Q35 96 51 104M86 87Q62 93 63 124'),
        dot(51, 119, 4.4),
        ink('M-4 136C33 109 75 134 75 154C76 182 36 184 28 200Q14 175 -10 196'
            'Q5 165 34 182C72 178 54 110 -3 134Z'),
        pen('M7 154C22 137 54 143 55 163M71 139C95 150 89 181 55 194Q39 200 35 215'
            'M-7 192C-19 213 3 229 13 213Q16 204 10 204M15 207C30 211 24 240 3 229Q-6 224 -8 214'),
        dot(10, 206, 5.2))
    return result



def last():
    result = {}

    def put(c, *parts):
        result[c] = together(*parts)

    left = together(entry(),
        ink('M0 90L20 95L42 173L26 182Z'),
        pen('M43 96Q41 102 34 104L48 153'))
    point = ink('M18 154Q25 177 6 182Q28 182 37 201Q46 181 64 183V181.8Q48 180 52 166'
                'L49 163Q43 178 36 151Z')
    right = together(
        ink('M53 84Q65 84 72 68Q76 84 89 86Q84 93 71 95L51 170H47Q72 88 53 84Z'),
        pen('M98 97Q94 104 82 106Q62 160 63 177M72 193Q48 193 42 216'))
    put('v', left, point, right)
    put('w', left, ink('M18 154Q25 177 6 182Q28 182 37 201Q46 182 55 182V181Q43 180 48 162L44 161Q43 182 36 151Z'),
        ink('M40 180L69 63L101 178L80 181L62 111L45 180Z'),
        pen('M43 215Q48 194 69 193M51 179L65 127M82 72L104 149'), move(point, 57), move(right, 57))
    put('x', entry(),
        ink('M0 99L22 89L62 165Q68 183 82 176Q83 185 68 191Q59 194 55 201'
            'Q50 190 32 183Q46 184 36 160Z'
            'M-19 186L26 133L36 135L-1 178Q11 174 18 171Q14 184 -5 188L-14 202Q-15 192 -27 187Z'
            'M40 87Q56 83 61 69Q66 86 81 84Q78 93 64 95L28 142L24 137Q67 87 40 87Z'),
        pen('M37 99Q34 102 41 118M89 93Q85 104 69 106L45 135M25 157L19 164'
            'M27 179Q17 194 -4 201M51 145C73 182 80 179 79 163Q79 157 74 157'
            'M82 161Q103 178 79 193Q68 201 63 214'), dot(74, 158, 4.3))
    put('y', left,
        ink('M18 154Q28 178 6 182C71 180 70 270 24 257C64 271 80 225 52 185Q46 176 52 163'
            'L48 160Q42 177 35 151Z'),
        ink('M53 84Q65 84 72 68Q76 84 89 86Q84 93 71 95L51 170H47Q72 88 53 84Z'),
        pen('M98 97Q94 104 82 106Q59 168 62 180C96 215 74 275 29 267'
            'C-7 261 0 216 24 216C42 216 40 243 27 242Q18 242 19 234'
            'M22 218Q36 221 25 233M6 241Q8 258 28 258M15 194Q32 191 50 205'), dot(24.5, 234, 5.2))
    put('z',
        ink('M-8 90Q6 86 14 69Q16 82 23 86L56 85Q64 80 68 69Q77 85 91 85'
            'Q84 95 77 95L16 180L47 180Q59 179 63 157Q68 170 81 174L78 202Q70 188 51 189'
            'L16 190Q7 192 3 202Q-3 190 -16 186Q-5 178 3 164V130L14 123L19 136L49 92H15V109'
            'Q8 96 -8 90Z'), ink('M12 144Q36 144 42 131Q45 143 56 147H15Z'),
        pen('M16 113Q19 102 33 102M100 96Q86 104 81 109L61 136M58 154L44 156'
            'M10 213Q20 197 61 199M88 178L90 207'))
    return result



def flag():
    return together(
        ink('M8 57C-2 22 65 6 58 40L114 9L113 8.5Q98 18 76 10C44 -8 -6 19 6 56Z'),
        pen('M19 58C-2 38 34 13 52 29M7 53Q10 58 12 58'))


def bar():
    return together(ink('M33 123Q39 104 50 104H74V117H50Q39 116 33 123Z'),
                    pen('M39 131Q43 124 49 124H69'))


def breast(long=False, enclosed=False):
    # Second shaft at 96 through 118.
    part = ink('M42 59L148 2L145 10L84 42V146Q84 158 44 175Q62 166 62 153V70Q62 54 42 59Z')
    if enclosed:
        part = pathops.op(part, ink('M0 3H125V210H0Z'), pathops.PathOp.INTERSECTION)
    if long:
        return together(part, bar(), ink('M96 33L118 21V173Q118 178 132 178L134 194H96Z'))
    return together(part, bar(),
        ink('M96 32L118 21V134Q118 147 129 152Q118 155 110 147Q98 161 79 165Q96 156 96 132Z'),
        pen('M98 171L114 157Q127 163 134 157Q127 151 128 136'))


def finish(x=0, style='short'):
    base = together(
        ink('M11 231C14 178 75 160 111 174C128 180 151 180 165 162Q159 180 139 188'
            'Q123 194 112 210C85 177 19 186 11 231Z'),
        pen('M14 216C2 266 53 257 39 236Q35 232 30 237'
            'M26 229C36 199 76 193 99 205M168 179C153 200 133 193 120 225'
            'M36 233C69 234 49 290 18 262Q13 257 13 251'),
        dot(31, 238, 5.8))
    if style == 'curl':
        curl = together(pen('M153 175C183 142 136 126 136 150C136 162 150 163 151 153'
                            'M163 148Q178 154 167 181'), dot(149, 153, 5.4))
        base = together(base, curl)
    if style == 'short':
        base = base.transform(.839, 0, 0, 1, 2, 0)
    return move(base, x)



def base_spark():
    return together(
        ink('M-21 182Q-17 169 0 173V156H21V174Q29 194 51 178Q47 191 30 193Q20 199 12 213Q3 192 -21 182Z'),
        pen('M33 172C30 151 61 157 49 182M51 164C72 190 29 197 16 228'),
        dot(34, 172, 5))


def high_top():
    return together(
        ink('M115 22L148 1Q163 37 190 9Q189 23 158 40Q150 19 116 20Z'),
        pen('M200 11Q197 29 183 36Q161 46 161 53'))


def fence():
    return together(pen('M117 102L163 80M117 129L165 106', 3.4),
                    stem(131, 96, 120).transform(.21, 0, 0, 1, 104, 0),
                    ink('M143 91L148 88V113L143 115Z'))


def tall():
    result = {}

    def put(c, *parts):
        result[c] = together(*parts)

    right = together(ink('M146 2C183 26 212 106 113 102L113 98C189 101 170 13 108 24Z'),
                     pen('M156 7C210 45 203 114 128 114V138M128 98V35Q150 34 165 53'))
    put('P', flag(), breast(), right, finish(style='curl'))

    put('R', flag(), breast(), right, finish(), move(fence(), 0, -32),
        ink('M137 114C194 124 156 221 205 219Q184 224 175 248C143 226 177 125 137 114Z'),
        pen('M150 111C200 131 178 222 198 220C220 217 206 189 197 204'
            'M210 208C222 232 194 226 186 258'), dot(197, 204, 4.7))
    put('B', flag(), breast(), finish(style='plain'), pen('M128 136V31Q156 32 166 50'),
        ink('M115 24L148 2C156 24 217 49 149 92C227 101 212 165 140 190L131 181'
            'C200 155 181 92 115 105V97C171 99 173 41 118 22Z'),
        pen('M185 35Q207 58 169 90M208 126C215 165 170 192 145 200'))
    put('D', breast(enclosed=True), fence(),
        ink('M17 57C8 -2 142 -6 157 47L185 55C176 -17 2 -22 17 57Z'),
        ink('M142 12Q182 24 183 54L198 57Q181 64 181 86V167Q182 180 200 186'
            'Q134 184 116 212Q84 170 13 226C33 177 83 163 135 190Q150 184 160 184V62Z'),
        pen('M17 46C8 63 33 78 43 57C48 44 32 34 25 50M15 54Q17 78 42 77'
            'C61 74 54 45 42 44M26 35C59 7 121 21 143 28M128 138V57Q129 45 152 44'
            'M170 15Q192 25 195 47M206 66Q191 77 191 95V163Q209 174 205 196'
            'Q151 195 122 225M13 223C4 269 68 258 38 237M24 230Q46 191 93 207'
            'M16 248C24 296 80 251 44 236'), dot(28, 51, 6.2), dot(39, 238, 6))
    put('H', flag(), breast(), high_top(), finish(),
        pen('M128 100V32Q146 24 158 39M128 136V114Q140 109 161 115'),
        ink('M118 98Q152 102 168 78Q180 98 201 101Q199 109 181 111V223Q181 241 193 255'
            'C164 245 159 235 159 206V116Q159 100 118 105Z'),
        pen('M207 111Q205 119 192 122V225Q193 253 203 265Q184 265 168 245'))
    # Straight right arm of E in the opening of Eminent.
    put('E', move(together(
        ink('M42 56L148 3L139 14L85 40V149Q83 166 44 180Q63 174 63 155V73Q63 52 42 56Z'),
        ink('M96 32L118 21V133Q118 143 129 151Q118 157 110 148Q96 161 79 165Q96 156 96 134Z'),
        pen('M97 170L115 157Q132 164 134 155C109 131 146 97 153 114L182 84'),
        bar(), high_top(), finish(style='curl'),
        ink('M113 98C150 61 156 99 174 81L154 110Q133 91 116 118Z'
            'M113 69L160 39Q123 70 115 93Z'),
        pen('M128 62V31Q151 29 158 40M139 86Q146 66 168 49')), -20))
    return result



def straight_foot():
    # The lower return of M and the closely related Y and I.
    return together(
        ink('M8 232C8 186 62 163 93 194Q102 190 126 189L131 194Q103 194 83 213'
            'C54 179 12 208 8 232Z'),
        pen('M10 219C-4 256 40 269 42 245Q41 235 31 238'
            'M23 240C20 212 54 202 73 216M39 237C67 237 48 289 12 263Q5 256 7 246'
            'M132 184Q143 189 142 205Q104 202 89 224'),
        dot(33, 243, 5.5))


def pinnacle(x, y=0):
    return move(ink('M-23 23Q-2 20 9 0Q18 20 40 23Q25 32 19 32V57H0V40Q0 23 -23 23Z'), x, y)


def straight_top():
    return together(
        ink('M97 29L146 1Q129 21 158 29Q137 32 130 47Q126 17 97 29Z'),
        pen('M142 23Q150 17 153 11'))


def narrow():
    result = {}

    def put(c, *parts):
        result[c] = together(*parts)

    shaft = together(flag(), breast(long=True))
    simple = together(shaft, straight_foot(),
        pen('M139 22Q128 31 128 49V180M67 168L96 152'))
    put('I', simple, ink('M113 21L146 4Q118 26 118 56L114 38Z'))
    put('L', flag(), breast(), high_top(), pen('M128 137V32Q142 25 158 38'), finish(style='curl'))
    put('F', breast(), high_top(), straight_foot(),
        pen('M128 136V29Q147 24 158 38M173 43V234Q189 254 174 263Q161 268 160 237V39'
            'M182 53V229Q193 234 186 248M128 139V117H159M143 201Q151 192 158 194'),
        ink('M117 89H161V103H117Z'), dot(160, 237, 6.6))
    put('J', flag(), pathops.op(breast(long=True), ink('M119 130H200V200H119Z'), pathops.PathOp.DIFFERENCE),
        ink('M96 140H118V196C118 261 50 267 42 227Q45 247 72 243Q97 235 96 208'
            'Q94 187 61 189Q64 180 96 174Z'),
        pen('M139 24Q132 32 132 47V195C128 268 45 280 43 230'
            'C39 205 77 195 74 220C71 231 52 229 56 218Q58 210 62 215'), dot(61, 219, 6))
    put('K', simple,
        pen('M132 118V37Q149 31 161 45M170 49L191 22'
            'M143 119Q160 109 188 119'),
        ink('M112 25L146 1Q160 36 188 7L160 42Q145 24 112 25Z'
            'M114 103C130 85 147 59 181 82Q174 98 179 113Q143 108 115 128L111 112'
            'Q130 108 156 101L155 80Q139 82 114 103Z'),
        ink('M122 119C174 112 176 136 177 178Q180 232 195 242'
            'C143 216 160 210 157 156Q155 115 122 119Z'),
        pen('M165 119Q192 127 188 171Q188 218 204 245Q185 245 166 227'))

    put('M', move(simple, 16),
        ink('M125 20Q133 34 155 29Q139 41 145 58L174 167L211 35H215L177 178'
            'Q177 190 189 193Q174 199 172 215Q169 198 155 192Q169 188 167 173L136 43Z'),
        pinnacle(210), stem(210, 45, 180), move(base_spark(), 210),
        pen('M165 36Q152 41 158 59L179 137M204 100L183 179M201 201Q183 205 182 225'
            'M257 33Q256 41 242 43V173'))
    down = together(
        ink('M44 61L125 -2Q111 8 117 26L157 108L184 35L192 31L162 114V175'
            'Q179 176 183 193H139V119L93 29L84 36L128 121V149Q128 168 89 179'
            'Q107 171 107 158V125L72 61Q67 50 44 61Z'),
        move(bar(), 25, 0), pen('M133 5Q124 15 129 23L165 90M106 186L146 166'))
    put('Y', flag(), down, move(straight_foot(), 39),
        ink('M162 20Q184 17 195 -2Q201 16 220 21Q210 39 190 32L175 65Q187 20 162 20Z'),
        pen('M219 41Q214 47 201 47L173 117V177'))

    return result



def round_body():
    # The second line descends through the scroll, ending in a round stop.
    return together(
        ink('M77 28C4 60 19 182 101 196'
            'C-22 188 -18 50 77 28Z'),
        pen('M53 57Q64 39 79 36'
            'M54 66Q40 65 40 81Q35 128 51 154M22 156C79 244 199 201 167 157'
            'Q162 151 155 151M47 166Q62 159 67 156M129 34V125Q129 145 136 149'
            'M140 39V151C114 161 148 187 144 167Q143 161 140 167'
            'M142 151C176 145 170 199 111 197Q73 197 61 176L81 161'
            'M142 167V254M155 193V249C170 277 134 268 137 258'),
        ink('M39 73L115 20V129Q115 143 124 150Q114 151 109 146Q102 161 83 167'
            'Q94 156 94 138V38L81 47V140Q80 152 47 166Q62 159 62 150V82Q62 61 39 73Z'),
        pen('M90 177Q109 165 114 157Q120 160 124 158'), dot(142, 168, 5), dot(142, 254, 5))


def rounds():
    result = {}

    def put(c, *parts):
        result[c] = together(*parts)

    put('C', round_body(),
        ink('M106 27L131 3Q137 34 164 10Q162 23 148 35Q141 45 141 58'
            'Q136 27 106 27Z'), pen('M171 9C171 34 154 31 154 61V150'))
    put('T', move(round_body(), 18, 1),
        ink('M5 58C-1 13 71 -8 123 5C159 15 190 43 191 -1'
            'Q197 23 166 48L158 69Q157 34 105 22C63 10 4 29 5 58Z'),
        pen('M5.5 51C4 90 48 71 32 55Q28 51 27 57M27 58C31 45 53 61 47 77'
            'C32 92 9 84 5 65M18 59C14 30 63 19 111 27'
            'M200 9C201 53 172 40 172 97V151'),
        dot(27, 56, 5))
    put('G', ink('M75 7C34 19 32 44 32 93Q31 182 69 195C-6 177 -18 30 75 7Z'),
        pen('M43 40Q58 14 70 16M53 52Q42 52 42 67V114Q41 166 54 184M17 154Q27 190 57 208'
            'M94 94V25Q106 21 115 35M159 5C156 27 128 26 127 49'
            'M80 112Q104 91 124 107M173 111Q168 119 157 120V164Q157 177 162 187'
            'Q149 186 142 180Q128 212 81 213C78 261 22 263 33 225'),
        ink('M35 54L110 -8Q127 21 151 0Q141 19 129 22L122 37Q117 16 81 18'
            'V138Q81 146 91 150Q84 152 72 144L64 209Q59 248 37 243'
            'Q27 239 32 224Q31 251 50 235Q61 225 61 176V62Q61 36 35 54Z'),
        ink('M78 118C91 95 112 100 129 75Q136 90 164 92Q158 103 147 104V165'
            'Q147 174 158 180Q143 182 136 161Q119 202 63 199L62 195'
            'C114 201 126 176 126 155V113Q116 86 78 118Z'),
        pen('M44 224Q44 214 35 220Q28 225 32 235M159 180L162 187M79 198L83 159'
            'Q103 162 105 150C83 134 94 99 125 118'), dot(44, 224, 5))

    oval = together(
        ink('M72 19C23 42 2 152 62 183Q91 204 125 187L140 170V63'
            'Q123 34 92 31V124Q92 148 83 155L44 177L47 172Q70 162 70 141V75Q69 54 45 67'
            'L117 0Q137 25 170 38Q158 49 161 65V157Q161 177 171 182'
            'Q155 174 144 183C41 293 -64 49 72 19Z'),
        pen('M48 163Q40 119 45 87Q46 79 57 78M42 58Q54 32 73 20'
            'M52 183L104 149L104 129L141 106'
            'M104 112V47Q119 47 141 68M176 47Q171 56 171 64V170Q171 182 178 191'
            'Q166 185 158 188Q118 230 78 210'),
        pen('M92 105L140 79M103 111L141 90', 3.6),
        ink('M112 95L116 92V105L112 107ZM124 87L129 84V98L124 101Z'))
    put('O', oval)
    put('Q', oval,
        ink('M72 187C40 231 74 231 89 217C81 246 27 235 62 189'
            'Q89 189 113 193Q142 213 156 195Q152 215 125 217L114 232Q99 211 75 213Z'),
        pen('M58 227C81 265 109 220 88 219M154 198Q179 200 155 217Q134 225 125 244'))

    return result



def open_caps():
    result = {}

    def put(c, *parts):
        result[c] = together(*parts)

    wing = flag().transform(.755, 0, 0, .976, 0, 0)
    foot_v = together(
        ink('M44 223C45 181 97 157 127 188Q138 184 150 181L163 186Q136 185 117 206'
            'C91 176 49 199 44 223Z'),
        pen('M46 211C36 244 74 258 78 236Q79 227 68 230M61 233C57 207 86 197 106 211'
            'M77 229C110 227 90 278 53 255Q43 248 43 237'
            'M179 195Q137 193 124 216'),
        dot(70, 234, 5.6))

    left_v = together(wing, foot_v, move(bar(), 7, -12),
        ink('M76 92H87L94 105H76Z'),
        ink('M39 57L104 4Q87 21 103 60L157 168L151 187H139L74 38L67 47L106 127'
            'Q117 149 85 164Q99 148 90 126L62 67Q55 52 39 57Z'),
        pen('M113 5Q104 12 114 37L145 102M88 175Q112 164 116 149'))
    put('V', left_v, pinnacle(164),
        ink('M136 158L164 54L163 30H184V56Q166 72 158 116L153 154Q155 179 168 186L142 186Z'),
        pen('M206 38Q195 47 188 64L164 158Q181 166 179 195'))
    put('W', left_v,
        pinnacle(163), pinnacle(242),
        ink('M137 167L163 52V38H183L217 144L242 46V32H261V56'
            'Q251 63 225 136Q211 177 245 171Q221 184 213 204'
            'Q204 181 184 180Q205 181 198 154L173 80L155 156Q152 176 168 186L139 186Z'),
        pen('M207 39Q204 45 197 47V59L218 114'
            'M284 38Q269 47 267 59L230 163Q264 175 249 186Q221 191 222 217'
            'M179 195Q179 174 164 162L178 107'))
    put('N', wing, move(bar(), 1, -11), pinnacle(158),
        finish(style='short').transform(.8, 0, 0, .94, 11, 5),
        pathops.op(ink('M35 54L101 0Q110 29 132 16Q128 34 116 36L158 111L158 44H178V158'
            'Q178 173 200 167L200 169Q168 177 162 203Q151 179 120 177Q133 169 115 138'
            'L78 79V138Q78 152 89 155H54Q72 152 72 135V64Q61 42 35 54Z'),
            ink('M74 33L84 26L162 163L149 162Z'), pathops.PathOp.DIFFERENCE),
        pen('M86 100V133Q86 147 99 154M139 38L134 46L160 85M201 28Q191 44 187 45V155'
            'M195 169L202 181Q179 188 169 214M135 176L109 173'))
    put('U', wing, move(bar(), -14, -8), pinnacle(147),
        ink('M35 57L114 0Q101 20 101 43V152Q101 160 114 166L92 175Q86 172 86 164V24L76 31V174Q77 189 92 197Q78 196 54 179Q43 172 32 172'
            'Q55 166 55 150V68Q55 45 35 57Z'),
        ink('M99 106L147 79V47H167V153Q168 171 181 171V173Q166 175 147 190'
            'Q107 233 58 182Q112 222 147 174V85L100 113Z'),
        pen('M122 14Q112 24 112 37V88M113 90L147 69M118 99V130M132 90V119'
            'M100 140L149 108M112 134V153Q114 159 125 166Q121 174 108 175'
            'M189 35Q189 42 179 46V161Q192 164 191 183Q171 185 158 196Q129 224 104 218'
            'C97 273 35 256 68 228'),
        ink('M89 164L96 161C90 202 97 260 65 250Q45 243 65 223C57 245 80 257 83 212Z'),
        dot(69, 227, 6))
    end_x = finish(style='short').transform(.763, 0, 0, .933, 0, 2)
    put('X', end_x, move(base_spark(), 119, -2),
        ink('M24 27Q39 18 50 0Q68 27 91 18Q88 31 71 36L139 156V178L116 163L49 48Q37 29 24 27Z'
            'M94 24Q118 18 131 1Q139 23 162 15Q159 34 141 35Q117 41 96 88L54 169H49'
            'L117 38Q113 25 94 24Z'
            'M54 114Q52 90 70 90H133Q138 106 117 108H73Q62 106 54 114Z'),
        pen('M31 48C11 39 31 23 43 34M90 63C77 46 93 32 99 38M35 56Q3 52 11 37Q14 29 26 27'
            'M91 108L57 173M164 35Q128 44 101 91'
            'M68 118H90M145 98Q143 116 129 118L147 150'), dot(30, 49, 4))
    put('Z', finish(style='plain').transform(1.03, 0, 0, .948, 0, 9),
        ink('M7 36Q55 -26 118 19Q136 33 163 25L114 95H159Q151 110 135 110Q115 109 111 142'
            'Q99 140 97 126L65 157L134 37L121 32L57 139Q40 166 8 170Q28 158 47 108H32'
            'Q39 92 59 92L88 43Q93 23 64 16Q33 8 7 36Z'),
        pen('M51 22Q77 20 88 41M169 38L133 86Q127 98 149 96'
            'M160 104L149 118Q121 116 116 145M37 117H54M174 143Q169 176 134 181'
            'M17 26C5 80 73 66 49 38Q24 23 22 44Q29 60 44 47'), dot(46, 46, 6))
    put('A', finish(style='short').transform(.88, 0, 0, .945, 0, 14),
        ink('M51 85L141 43L121 59Q113 60 112 71L104 135Q99 154 110 160'
            'Q104 161 100 155Q87 166 66 169Q82 164 86 141L96 67Q90 67 85 70L74 137'
            'Q68 166 36 171Q51 165 54 151L63 99Q66 80 51 85Z'),
        ink('M27 137Q30 114 47 114H62V126H42Q34 126 27 137Z'
            'M100 114H151V127H101Z'),
        pen('M34 147L40 137H58M82 175L105 163Q114 171 124 168'
            'Q119 156 123 137H149M115 112L132 54'),
        ink('M42 41C42 7 131 -23 154 42Q163 28 179 36Q159 43 164 81L183 179'
            'Q185 196 200 182L199 186Q179 194 173 210Q163 195 144 195Q144 183 158 180L138 46'
            'C124 -9 50 13 42 41Z'),
        pen('M43 36C34 74 77 74 75 55Q75 46 71 46'
            'M79 44C100 65 61 78 59 67M56 42Q55 52 62 53M62 29Q86 3 127 27'
            'M132 6Q151 10 162 30M185 46C164 56 186 97 195 172'
            'M198 184C226 161 194 152 195 170'
            'M215 168C230 190 195 198 179 222'),
        dot(72, 48, 5.6), dot(195, 173, 5))
    put('S', ink('M11 231C13 181 79 160 112 190L133 178Q115 195 107 213'
            'C84 177 20 189 11 231Z'),
        pen('M14 216C2 266 53 257 39 236Q35 232 30 237'
            'M26 229C36 199 76 193 94 205M135 190Q120 201 114 225'
            'M36 233C69 234 49 290 18 262Q13 257 13 251'),
        dot(31, 238, 5.8),
        ink('M17 55Q76 39 111 0Q124 32 150 8Q146 22 117 43'
            'Q111 22 88 26V88L66 94V38L55 45V105L45 119Q37 99 15 107'
            'Q18 98 33 94V71Q33 55 17 55Z'),
        pen('M99 83V31L111 31M154 21C151 37 125 36 121 57M24 117Q39 123 46 129'
            'M47 146C52 174 107 156 100 135'),
        ink('M75 144C37 181 11 87 100 84C167 77 196 137 121 187L109 194'
            'C176 140 130 71 75 95C31 112 48 158 71 143C82 135 71 118 60 135'
            'C59 116 83 113 86 131Q86 140 75 144Z'),
        pen('M65 121Q82 89 122 105M140 85C194 101 181 163 135 190'
            'M82 134L139 107M55 179L145 136M87 181L140 154'),
        ink('M96 125L101 123V157L96 159ZM112 118L119 115V150L112 152Z'),
        dot(68, 129, 7))
    return result



def one(long=False):
    shaft = together(
        ink('M6 85Q43 39 46 -9Q57 29 80 26Q78 37 60 37V151Q60 182 88 166'
            'Q61 187 57 199Q49 188 40 181Q34 189 22 201Q40 179 40 158V62Q39 48 36 46'
            'Q17 76 6 85Z'),
        pen('M16 95L35 68M88 43Q84 49 71 51V144M83 170C110 156 81 114 74 141'
            'M95 137Q111 161 92 176Q69 189 66 213'), dot(77, 143, 5.8))
    if long:
        shaft = pathops.op(shaft, ink('M10 164H40V215H10Z'), pathops.PathOp.DIFFERENCE)
        return together(shaft, downstroke(40))
    return together(shaft, pen('M33 210L48 193'))


def downstroke(x):
    return move(together(
        ink('M0 149H6C8 247 -9 258 -23 258Q-37 258 -35 240C-35 259 -10 257 -6 230Q0 203 0 149Z'),
        pen('M17 186C15 217 5 276 -29 259'), dot(-32, 242, 6)), x)


def four(long=False):
    shaft = together(
        ink('M8 148V136'

            'H63V95Q63 85 57 78L69 83Q76 64 94 54Q82 67 82 94V136H102Q108 136 111 126'
            'V156Q109 148 101 148H82V164Q82 187 107 170Q99 182 88 183L75 200L63 187'
            'L50 201Q63 187 63 168V148Z'),
        ink('M30 34C31 24 51 20 56 0Q63 22 81 27C65 28 59 40 51 60Q60 17 30 34Z'),
        pen('M40 41Q26 49 31 32M9 136C9 109 48 81 54 50M21 132C25 106 71 42 86 42'
            'M102 67Q93 79 93 95V136M18 158H62M111 160Q90 154 95 172M120 139V164'
            'M113 180Q95 193 85 211'), dot(37, 39, 4.8))
    if long:
        shaft = pathops.op(shaft, ink('M40 172H63V210H40Z'), pathops.PathOp.DIFFERENCE)
        return together(shaft, downstroke(63))
    return together(shaft, pen('M59 210L64 202'))


def extras():
    return {'one.long': one(True), 'four.long': four(True)}


def numerals():
    result = {'1': one(), '4': four()}

    def put(c, *parts):
        result[c] = together(*parts)

    put('2',
        ink('M10 57C16 29 42 29 55 0Q74 26 111 26Q109 38 98 39C136 91 88 140 31 161'
            'Q40 165 44 173Q78 167 85 153Q93 174 111 153Q108 168 86 181'
            'L82 195Q71 162 39 186L33 197Q26 179 7 172C40 156 85 126 85 83'
            'C85 26 29 11 10 57Z'),
        pen('M12 51C-7 104 53 130 57 81C58 54 24 50 28 77M10 88C22 145 100 99 59 63'
            'M30 42Q53 29 72 49M120 40L109 50C139 125 69 143 51 166L54 172'
            'M119 159Q116 171 104 181Q95 189 86 211M38 211Q52 184 76 191'), dot(34, 73, 7.2))
    return result


def marks():
    return {
        '.': together(ink('M4 192Q12 189 17 180Q22 189 31 192Q20 196 17 205Q14 196 4 192Z'),
                      pen('M36 198Q26 201 22 213')),
        '-': together(ink('M5 121Q17 133 41 121V151Q25 141 5 151Z'),
                      pen('M10 160Q28 148 49 159V128')),
    }



def figures():
    result = {}

    def put(c, *parts):
        result[c] = together(*parts)

    def foot_figure(body):
        return together(
            ink('M9 153C20 190 92 167 89 122' + body +
                'Q109 161 109 177Q74 176 55 200Q48 187 32 182Q13 175 9 153Z'),
            pen('M62 213Q83 187 120 188Q122 177 115 169'))


    tail_figure = together(
        pen('M22 154C53 180 68 124 30 119M15 166C-11 132 29 99 41 132Q44 153 25 149'
            'Q18 147 22 140'), dot(27, 139, 6))
    put('3', tail_figure,
        ink('M12 52C18 26 52 22 58 0Q85 36 111 28Q112 38 103 42'
            'C126 68 90 91 54 91Q90 88 88 62C85 30 23 14 12 52Z'),
        foot_figure('C87 95 64 86 44 94V85C93 82 133 115 98 161'),
        pen('M11 54C6 101 81 82 53 55Q45 47 34 52M45 80L45 90'
            'M16 42C-1 77 42 83 48 69C57 50 29 46 27 61Q27 66 35 65'
            'M35 51Q57 26 80 50M123 42Q116 49 115 49Q130 78 98 93'
            'M53 111Q71 98 85 112M103 98Q139 120 115 169'), dot(35, 62, 5))
    put('5', tail_figure,
        ink('M28 0Q51 31 98 3Q96 38 48 34L32 33Q34 22 28 0Z'),
        foot_figure('C86 66 36 71 16 101C31 57 145 59 98 161'),
        pen('M31 28Q31 58 16 100M112 14C108 37 80 49 42 45L40 66M33 101Q61 82 77 100'
            'M100 81Q139 112 115 169'))
    put('6', ink('M75 2C16 4 -1 132 67 170Q96 184 97 126C98 73 49 68 33 110'
            'Q40 84 63 60Q81 79 95 71L93 86Q135 146 71 186L59 200Q43 179 9 180'
            'Q12 168 23 168C-13 115 6 3 75 2Z'),
        pen('M57 5C102 -9 105 44 76 34Q63 29 73 23M89 7Q105 9 109 26'
            'Q110 46 94 49Q76 50 66 34M33 111C29 56 46 13 71 18Q80 19 78 24'
            'M106 78Q102 84 105 88C132 117 118 159 97 179Q70 200 68 212'
            'M61 164Q35 145 39 118L46 119C35 98 66 87 83 105'), dot(74, 23, 6.3))
    put('7', ink('M7 4Q40 30 102 6C99 87 51 96 51 146Q53 193 86 179'
            'Q59 190 54 200Q41 178 21 178Q30 172 30 154C30 96 89 96 98 30Q55 43 19 32Z'),
        pen('M18 31C-7 55 15 88 35 66C46 51 31 41 29 52M10 64Q22 95 46 75Q58 64 47 51'
            'Q85 54 89 46M114 18C110 97 32 124 68 177'
            'M76 181C107 180 91 144 78 158M96 155C120 183 73 195 63 209'),
        dot(31, 54, 6.3), dot(78, 160, 5.7))
    put('9', ink('M38 28Q52 14 56 0Q66 20 99 23Q98 32 90 36C136 117 79 236 26 192'
            'C96 223 106 9 38 28Z'),
        ink('M52 17C6 44 2 117 48 116Q70 117 77 77Q75 102 63 117Q51 124 50 140'
            'Q43 127 18 126L22 115C-11 77 18 32 52 17Z'),
        pen('M108 31Q99 37 104 43C156 133 76 243 23 193'
            'M62 34C25 28 15 80 49 110M87 91Q85 106 72 120Q58 134 58 150'
            'M30 194C4 171 35 144 42 170Q40 176 34 175M29 160C65 163 51 193 35 188'),
        dot(35, 173, 5.1))
    put('0',
        ink('M22 30Q46 26 58 5Q67 25 84 35C48 23 6 83 26 155Q41 189 63 178'
            'C112 155 107 54 77 31C130 61 107 150 94 166L101 175Q70 177 57 200'
            'Q50 186 29 177C-7 151 4 62 29 40Q21 41 22 30Z'),
        pen('M53 172C-5 160 44 19 86 55M76 14C127 54 131 126 104 170'
            'Q115 176 113 187Q85 187 65 212'))
    put('8', foot_figure('C86 114 65 109 48 104Q-4 92 22 41Q12 39 14 32Q41 30 58 0'
            'Q66 16 87 24L95 33C51 12 3 61 50 83C88 98 136 112 98 161'),
        pen('M86 25C111 41 107 81 75 96M43 99C-11 111 5 173 36 177'
            'M39 174C7 148 17 114 56 105M50 84C26 56 56 29 89 53'
            'M76 10C104 20 137 61 96 96Q141 124 115 169'))
    return result



def forms():
    return (small() | more() | lower() | last() | tall() | rounds() |
            open_caps() | narrow() | numerals() | figures() | marks() | extras())


def spacing(key, path):
    left, _, right, _ = path.bounds
    span = right - left
    end = 6 if key.islower() else 7
    if key in ('.', '-'):
        end = 11
    width = 148 if key[0].isdigit() or key.endswith('.long') else round(span + 2 * end)
    origin = round(SCALE * ((width - span) / 2 - left))
    return width * SCALE, origin


def drawings():
    encoded = {' ': dict(advance_width=414, path='')}
    extra = {}
    for key, path in forms().items():
        advance, x = spacing(key, path)
        pen = SVGPathPen(None)
        grid = RoundingPen(pen, roundFunc=lambda v: round(v * 64) / 64)
        path.draw(TransformPen(grid, (SCALE, 0, 0, -SCALE, x, SCALE * 200)))
        table = encoded if len(key) == 1 else extra
        table[key] = dict(advance_width=advance, path=pen.getCommands(),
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
