"""Herman Ihlenburg’s Grolier.

Design coordinates start at the capital line. The baseline is 200.
The body of a short letter occupies the lower 96 units. The slope
of the strokes is in the curves themselves. No synthetic slant is used.
"""
import pathops
from fontTools.pens.roundingPen import RoundingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path

SCALE = 6
METRICS = dict(units_per_em=1920, cap_height=1200, x_height=576, ascent=1344,
               descent=-624, win_ascent=1344, win_descent=624, line_gap=84)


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


def window(p, *pieces):
    return pathops.op(p, combine(*pieces), pathops.PathOp.DIFFERENCE)


def put(t, key, *parts, bearing=6, advance=None):
    p = combine(*parts)
    x, _, X, _ = p.bounds
    t[key] = (advance or round(X-x)+2*bearing, move(p, bearing-round(x*6)/6))


def lower_bowl():
    # The narrow blunt foot turns to meet the right stem.
    return ink('M66 116C61 108 55 103 47 103C23 103 3 145 3 174'
               'Q3 190 13 201Q39 192 56 175L56 171'
               'Q38 188 22 192Q15 185 15 169C15 146 30 107 44 107'
               'Q55 107 63 126Z')


def ankle(x=0):
    return move(ink('M65 105H78L59 177Q54 200 76 186L77 188'
                    'L51 201Q42 197 47 177Z'), x)


def rising(x=0):
    # Curved top and shaded right terminal of h, k, b and l.
    return move(ink('M5 200Q9 195 12 183L40 71C46 46 57 29 77 29'
                    'C93 29 97 42 85 42C80 42 73 34 68 34C61 34 55 44 50 68'
                    'L22 182Q18 199 5 200Z'), x)


def round_letters():
    t = {}
    put(t, 'a', lower_bowl(), ankle())
    put(t, 'd', lower_bowl(), ankle(),
        ink('M65 105L79 51Q82 39 62 46L61 44L96 31L78 105Z'))
    put(t, 'g', ink(
        'M65 105H78L48 226C39 262 26 278 5 278'
        'C-25 278 -30 219 13 200Q3 190 3 174C3 145 23 103 47 103Q57 103 63 114Z'
        'M60 123Q53 107 44 107C30 107 15 146 15 169Q15 185 22 194'
        'Q38 184 48 180Z'
        'M47 184C-18 216 -18 275 6 275C23 275 30 259 37 227Z'))
    put(t, 'b', ink(
        'M6 168L30 71C36 46 47 29 67 29C83 29 87 42 75 42'
        'C70 42 63 34 58 34C51 34 45 44 40 68L25 128'
        'C34 115 47 103 64 103C100 103 68 201 29 201Q-2 201 6 168Z'
        'M23 140L17 165Q9 198 30 198C53 198 81 110 57 110Q41 110 23 140Z'))
    put(t, 'c', ink(
        'M64 117C64 109 55 103 46 103C22 103 3 147 3 174Q3 191 12 201'
        'Q40 199 61 176L59 174Q42 192 23 195C4 186 27 107 44 107'
        'C52 107 51 121 59 121Q64 121 64 117Z'))
    put(t, 'e', eye())
    put(t, 'o', seed())
    put(t, 'œ', seed(), move(eye(), 57))
    put(t, 's', ink(
        'M70 117C70 108 57 103 45 103C24 103 11 117 11 131'
        'C11 158 60 152 60 178C60 189 49 198 34 198'
        'C16 198 18 177 9 177C-6 177 7 201 34 201C55 201 71 187 71 169'
        'C71 143 18 145 18 125C18 115 29 106 44 106C56 106 57 121 65 121Q70 121 70 117Z'))
    return t


def eye():
    return ink('M20 151C51 150 65 135 65 119Q65 103 48 103'
               'C23 103 3 147 3 174Q3 191 13 201Q39 197 60 178L58 176'
               'Q41 191 23 195Q10 186 20 151Z'
               'M21 148C25 128 36 106 48 106C61 106 47 147 21 148Z')


def seed():
    return combine(
        ink('M56 100C28 122 6 129 6 164C6 183 17 194 29 200L40 193'
            'C28 187 18 175 18 157Q18 128 58 102Z'),
        ink('M44 110C55 115 68 129 68 148C68 180 35 197 22 209L20 206'
            'Q56 179 56 151Q56 132 35 115Z'))


def forms():
    return round_letters() | strokes() | curls() | looped() | return_stems() | bowls() | turns() | last() | figures() | marks()

def plain(x=0):
    return move(ink('M0 117L35 103L11 200H-1L18 124Q21 112 1 119Z'), x)


def hook(x=0):
    return move(ink('M25 124L75 103L56 178Q51 200 73 186L74 188'
                    'L48 201Q39 197 44 177L58 124Q61 112 26 127Z'), x)


def right_leg(x=0):
    return move(ink('M0 117L35 103L16 178Q11 200 33 186L34 188'
                    'L8 201Q-1 197 4 177L18 124Q21 112 1 119Z'), x)


def curl(x=0):
    # The common return on y and j.
    return move(ink('M0 117L35 103L2 235C-6 264 -18 273 -36 273'
                    'C-60 273 -54 255 -42 261C-32 266 -18 284 -9 232'
                    'L18 124Q21 112 1 119Z'), x)


def strokes():
    t = {}
    put(t, 'i', right_leg(), dot(35, 56, 7.6))
    put(t, 'j', curl(), dot(35, 56, 7.6))
    put(t, 'n', plain(), hook())
    put(t, 'm', plain(), hook(40),
        ink('M25 124L75 103L51 200H39L58 124Q61 112 26 127Z'))
    arch = ink('M0 117L35 103L16 178Q11 199 54 171L54 175L6 201'
               'Q-1 196 4 177L18 124Q21 112 1 119Z')
    put(t, 'u', arch, right_leg(42))
    put(t, 'y', arch, curl(42))
    put(t, 'r', plain(), ink(
        'M23 134C41 100 66 97 66 111C66 123 53 115 46 115'
        'Q38 115 23 140Z'))
    put(t, 'h', rising(-5), hook(3))
    put(t, 'l', ink(
        'M12 201Q5 193 10 172L35 71C41 46 52 29 72 29C88 29 92 42 80 42'
        'C75 42 68 34 63 34C56 34 50 44 45 68L21 171Q16 200 48 182L49 184Z'))
    put(t, 'k', rising(), ink(
        'M33 125C53 99 85 95 85 118C85 136 65 157 24 157L24 154'
        'C51 154 73 143 73 122C73 103 51 106 32 133Z'),
        ink('M46 152C56 179 38 263 78 275L79 273'
            'C51 265 75 214 49 152Z'))
    put(t, 't', ink(
        'M68 42C42 46 37 67 30 93L10 171Q5 194 16 201Q32 197 45 184L43 182'
        'C26 198 17 195 22 174L43 90Q54 45 68 44Z'), rule(10, 105, 56, 110))
    put(t, 'f', ink(
        'M12 264C2 260 -3 274 14 274C56 274 61 235 69 201'
        'L99 75C104 53 108 42 114 42C123 42 134 53 134 42'
        'C134 30 99 27 89 72L53 215Q40 279 12 264Z'),
        pen('M55 108L110 108', 5))
    put(t, 'p', ink(
        'M47 79L82 65L44 218Q31 261 9 271L8 269'
        'Q22 263 33 215L65 93Q70 74 48 81Z'),
        ink('M33 132L98 103C132 125 96 201 69 201C53 201 54 185 62 185'
            'C70 185 65 198 73 198C88 198 111 112 88 111L33 135Z'))
    put(t, 'q', lower_bowl(), ink(
        'M65 105H78L47 228Q39 260 20 270L19 268Q30 260 36 224Z'))
    return t

def double_u(long=False):
    entry = (ink('M9 122C-15 158 -67 133 -67 94C-67 61 -32 53 0 53'
                 'C41 53 80 94 98 86C106 82 88 68 101 68'
                 'C119 68 117 96 83 96C47 96 7 70 -26 70'
                 'C-83 70 -70 160 7 120Z') if long else
             ink('M13 123C-3 93 23 74 79 101L79 103C44 101 5 86 15 122Z'))
    first = (ink('M26 126C12 141 -6 178 22 204L35 196'
                 'Q-2 166 29 127Z') if long else
             ink('M68 102C27 122 -13 145 22 204L35 196'
                 'C1 154 27 127 72 103Z'))
    return combine(entry, first,
        ink('M13 210C53 185 86 156 86 132C86 102 24 127 76 205L89 197'
            'C39 149 77 107 78 135C79 158 50 182 13 207Z'),
        ink('M69 210C113 182 135 142 129 115C125 97 114 99 116 117'
            'C122 160 105 181 69 207Z'))


def curls():
    t = {}
    put(t, 'v', ink(
        'M19 116C21 130 5 124 9 113C14 95 43 101 43 130'
        'C43 154 0 182 45 198L35 205C-16 184 37 151 37 124'
        'C37 99 11 107 19 116Z'),
        ink('M25 216C68 184 91 149 81 112C77 98 63 100 67 119'
            'C76 159 61 183 25 212Z'))
    put(t, 'w', double_u())
    put(t, 'w.long', double_u(True))
    put(t, 'x', ink('M19 121L54 103L77 178Q81 198 105 185L106 188'
                    'L74 203L45 126Q40 114 20 123Z'),
        ink('M7 199C7 190 22 201 36 190C56 173 84 103 103 103'
            'C117 103 115 119 102 116C78 109 47 217 11 207Q6 206 7 199Z'))
    put(t, 'z', ink(
        'M20 125C42 76 85 131 111 101L113 103C77 148 49 88 22 126Z'),
        pen('M107 108L44 184', 3.65), pen('M41 148H93', 6),
        ink('M9 201C16 177 43 174 58 195Q93 238 116 211L118 213'
            'C102 243 72 232 58 203Q44 173 9 201Z'))
    return t

def shoulder(x=0, y=0):
    # The small stroke leading up to the pointed heads of H, I, K and N.
    return move(ink('M145 8C128 28 97 41 74 39C56 38 58 16 79 20'
                    'C101 24 121 28 145 5Z'), x, y)


def left_arm(x=0):
    return move(ink('M16 207C-6 203 1 181 22 190C54 204 68 214 82 163'
                    'L110 54Q121 17 153 0L155 2Q137 13 127 50'
                    'L100 155Q82 219 16 207Z'), x)


def flourish(x=0, small=False):
    if small:
        return move(combine(
            pen('M-50 202C6 195 63 199 63 236C63 285 -26 290 -26 251'
                'C-26 225 5 225 5 239', 3.25), dot(5, 239, 6.2)), x)
    return move(combine(
        pen('M-45 202C-28 199 50 190 50 234C50 254 31 265 0 265'
            'C-31 265 -60 244 -87 244C-134 244 -134 272 -94 272'
            'C-56 272 -38 232 -9 232Q2 232 2 242', 3.3),
        ink('M-1 264V266.6C-38 267 -62 247.5 -88 247.5Q-104 247.5 -114 250'
            'Q-104 241 -86 241C-51 241 -38 261 -1 264Z'),
        dot(2, 242, 5.6)), x)


def straight(x=0):
    return move(ink('M-49 202Q-19 201 -14 181L15 56C24 21 37 0 68 0'
                    'C95 0 105 22 87 22C77 22 70 5 59 5'
                    'Q40 5 30 55L-3 200Z'), x)


def looped():
    t = {}
    put(t, 'A', ink(
        'M18 199C2 193 13 174 31 184C67 205 99 161 124 107'
        'C158 34 185 -3 223 -3C265 -3 284 24 259 21'
        'C227 18 197 -44 130 110C106 165 81 223 18 199Z'),
        ink('M211 1L226 0L179 200L129 202Q161 199 166 181Z'),
        rule(126, 114, 191, 122), flourish(175), bearing=8)
    put(t, 'H', left_arm(), shoulder(), straight(174),
        pen('M71 124C63 124 56 107 90 107H212Q240 107 230 94', 5),
        dot(71, 124, 5.5), dot(230, 94, 5.5), flourish(171), bearing=8)
    put(t, 'I', shoulder(-41, -2), straight(60), flourish(57, True), bearing=8)
    put(t, 'K', left_arm(14), shoulder(14), ink(
        'M100 166C146 80 193 5 247 5C269 5 270 26 249 24'
        'C192 18 141 99 100 174Z'),
        ink('M152 83L162 70L190 201H137Q177 201 171 178Z'),
        pen('M142 202C197 195 234 203 234 231C234 276 189 278 149 258'
            'C106 236 50 226 50 262C50 294 105 287 105 271', 3.18),
        dot(105, 271, 6.3), bearing=8)
    put(t, 'N', left_arm(9), shoulder(9),
        ink('M133 53Q186 -2 223 -3C299 46 256 132 177 184L174 182'
            'C241 135 282 57 209 3Q187 4 132 59Z'),
        ink('M126 189C160 149 232 229 257 189C241 239 151 170 126 193Z'),
        pen('M127 190C107 210 139 220 178 182M250 197C273 172 247 159 244 175', 3.21),
        dot(244, 175, 5.9), bearing=8)
    return t

def upturn(x=0, y=0):
    # The stroke rises from a little loop and curls into a dot.
    return move(combine(
        ink('M12 194C4 226 68 221 86 146L104 72C112 34 126 31 136 31'
            'C148 31 153 40 147 46L145 45C150 35 137 31 130 36'
            'C120 44 118 67 112 92L98 147C80 220 1 231 9 194Z'),
        dot(146, 45, 5.8)), x, y)


def cradle():
    return ink('M9 195C33 143 97 223 147 198L147 202'
               'C103 233 35 165 11 197Z')


def return_stems():
    t = {}
    put(t, 'B', upturn(), cradle(),
        ink('M45 124C-7 63 54 -1 107 -1C199 -1 193 111 142 111'
            'C105 111 143 73 175 118C200 157 163 197 144 203L141 201'
            'C184 182 179 140 161 115C145 94 118 108 142 108'
            'C188 108 191 11 111 11C63 11 1 62 47 122Z'), bearing=8)
    put(t, 'D', upturn(), cradle(),
        ink('M141 201C195 170 219 12 115 12C70 12 37 50 37 95'
            'C37 167 115 183 155 111L158 112C120 189 33 170 33 95'
            'C33 40 73 -2 120 -2C219 -2 213 154 144 203Z'), bearing=8)
    put(t, 'P', ink(
        'M23 208C15 205 14 188 31 192C66 211 86 221 99 159'
        'L118 82C124 54 137 37 156 37Q176 37 169 53L166 52'
        'Q170 37 152 42C141 45 138 66 132 90L113 164Q94 237 23 208Z'),
        dot(166, 52, 6),
        ink('M73 163C-1 86 67 -1 134 -1C223 -1 220 144 136 144'
            'C73 144 69 64 112 51L113 54C73 68 77 141 136 141'
            'C208 141 221 12 137 12C60 12 18 97 75 161Z'), bearing=8)
    put(t, 'R', upturn(10, -1),
        ink('M18 194C44 137 133 234 161 184Q158 204 128 206'
            'C90 208 45 171 20 196Z'),
        pen('M153 177C166 176 165 188 153 195', 3.4), dot(155, 177, 5.9),
        ink('M90 109C40 72 79 -4 161 -4C279 -4 249 105 187 105'
            'C143 105 178 59 201 109C219 149 182 224 205 257L199 258'
            'C169 223 221 122 188 96C168 81 161 101 187 101'
            'C242 101 258 10 162 10C82 10 47 70 92 107Z'),
        pen('M200 256C252 311 258 257 210 257C182 257 136 272 99 272'
            'C65 272 38 256 52 242', 3.55), dot(52, 242, 6.8), bearing=8)
    put(t, 'L', ink(
        'M33 198C24 225 109 220 134 145L159 48C169 2 217 -24 258 15'
        'C281 37 256 47 240 23C200 -33 180 21 172 56L150 145'
        'C130 214 19 240 29 196Z'),
        ink('M29 198C56 136 163 233 228 187C261 164 245 127 222 127'
            'C198 127 195 153 209 153L209 157C190 157 194 123 222 123'
            'C254 123 266 170 229 195C156 245 61 154 32 201Z'),
        dot(209, 155, 7), bearing=8)
    return t

def pointed():
    return combine(
        ink('M119 -4C67 33 22 47 22 119C22 161 42 194 78 213'
            'L103 198C61 184 38 153 38 110Q38 51 119 1Z'),
        ink('M119 -4C152 12 171 44 171 88C171 148 124 200 65 225L63 222'
            'C118 193 155 150 155 84C155 48 135 22 102 10Z'))


def capital_c(short=False):
    base = 'L56 201' if short else 'L68 202'
    return ink('M108 -2C52 -2 9 70 9 139C9 164 18 193 41 211'+base+
               'Q25 176 25 128C25 56 67 2 102 2C127 2 137 33 153 33'
               'C178 33 148 -2 108 -2Z')


def bowls():
    t = {}
    put(t, 'O', pointed(), ink(
        'M68 123C59 101 82 90 103 105C120 117 128 113 130 103'
        'C133 92 143 103 134 115C111 142 84 95 78 119Q75 129 68 123Z'), bearing=8)
    put(t, 'Q', pointed(), ink(
        'M65 118C53 93 103 87 111 137C117 171 119 211 136 222'
        'C157 236 155 251 143 250C117 247 114 179 108 139'
        'C103 105 85 105 78 116Q72 128 65 118Z'), bearing=8)
    put(t, 'C', capital_c(),
        ink('M41 211Q108 200 150 140L147 139Q111 192 48 204Z'), bearing=8)
    put(t, 'G', move(capital_c(True), 39),
        ink('M80 209C109 189 138 180 155 138L158 141Q142 186 80 211Z'),
        pen('M109 141C83 146 92 108 121 108H198Q214 108 209 96', 4.2),
        dot(109, 141, 5.4), dot(209, 96, 5.4),
        ink('M162 108H177C157 167 144 243 180 255L178 258'
            'C136 244 140 164 162 108Z'),
        pen('M177 256C219 282 230 242 191 242C154 242 130 279 80 279'
            'C18 279 8 217 36 233', 3.86), dot(36, 233, 6.1), bearing=8)
    put(t, 'E', ink(
        'M186 23C199 50 165 42 156 20C142 -11 83 1 83 48'
        'C83 105 144 102 132 82C118 58 45 71 45 139'
        'C45 207 147 228 167 165C176 136 197 146 187 166'
        'C161 241 27 215 27 143C27 75 119 51 135 81'
        'C150 108 66 118 66 49C66 -20 160 -8 186 23Z'), bearing=8)
    put(t, 'F', ink(
        'M18 200C4 191 13 171 32 185C75 217 90 190 102 137L118 68'
        'Q130 19 176 15L176 18Q146 23 132 75L116 141Q95 241 18 200Z'),
        ink('M64 123C19 89 49 -8 128 0Q197 9 216 -2'
            'Q198 21 158 17C73 3 18 67 67 121Z'),
        pen('M78 106H164Q178 106 177 117', 6.5),
        dot(176, 117, 6.6), dot(171, 32, 5.2),
        pen('M154 20Q160 20 171 32', 3.27), bearing=8)
    put(t, 'J', ink(
        'M24 278C5 274 2 251 29 261C81 283 106 289 124 206L161 47'
        'Q170 10 198 0L200 4Q185 10 176 53L139 213Q119 307 24 278Z'),
        ink('M109 176Q78 150 78 104C78 18 225 19 209 0'
            'C196 -12 190 16 169 24C77 63 92 145 112 174Z'), bearing=8)
    return t

def turns():
    t = {}
    put(t, 'M', ink(
        'M68 103C8 96 17 -3 85 -3C135 -3 167 46 143 124L136 135'
        'C163 54 123 14 83 14C28 14 26 90 68 100Z'),
        ink('M205 7C119 71 174 230 24 208C4 205 8 178 33 190'
            'C145 244 119 62 203 3Z'),
        ink('M196 8L211 -2C260 58 241 180 189 210'
            'C153 234 176 31 278 5C298 -2 328 13 358 -1L345 17'
            'C322 29 309 7 271 12C208 22 162 214 200 190'
            'C239 160 234 44 196 8Z'),
        ink('M345 7L351 6C284 78 265 152 296 202L276 210'
            'C245 157 277 79 345 7Z'), pen('M278 209Q308 198 332 176', 3.6), bearing=8)
    put(t, 'S', ink(
        'M208 0C175 34 128 -6 91 10C33 35 81 63 116 78'
        'C158 96 185 108 182 151C178 225 55 230 20 185C4 165 26 155 42 177'
        'C82 233 178 203 177 153C176 91 59 101 59 44'
        'C59 17 79 -1 111 -1C143 -1 179 12 208 0Z'),
        ink('M196 8C84 114 80 139 92 158C98 168 106 166 110 156'
            'C112 187 62 185 80 138C94 101 138 59 191 8Z'), bearing=8)
    put(t, 'T', ink(
        'M17 93C1 41 68 -2 118 -2C165 -2 220 31 244 4'
        'C223 53 159 14 104 14C37 14 26 59 31 87Q35 110 17 93Z'),
        ink('M175 33C82 66 36 215 122 215C193 215 214 103 163 103'
            'C133 103 110 148 134 168L131 171C99 147 129 90 162 90'
            'C232 90 202 219 122 219C18 226 39 55 175 30Z'), bearing=8)
    put(t, 'U', ink(
        'M40 100C-8 81 21 -4 75 -4C129 -4 131 53 83 106'
        'C53 140 56 177 75 201L55 211Q29 168 80 103'
        'C118 54 118 13 70 13C23 13 3 78 42 98Z'),
        ink('M55 207C138 155 220 70 211 11C155 63 136 156 160 201L142 210'
            'C120 152 156 42 224 -3C241 47 159 152 56 211Z'),
        pen('M143 209Q176 196 197 177', 3.6), bearing=8)
    put(t, 'V', ink(
        'M58 81C15 40 57 0 113 0C155 0 203 25 224 0'
        'C197 47 135 11 90 18Q37 27 61 79Z'),
        ink('M171 12C90 68 71 131 113 186L97 201C41 140 86 63 167 12Z'),
        ink('M81 215C174 158 213 81 193 52C179 32 169 51 175 69'
            'C190 115 134 171 80 211Z'), bearing=8)
    put(t, 'W', ink(
        'M38 109C-14 68 35 -8 105 7C140 14 166 35 198 33Q223 30 210 17'
        'L213 15C238 35 196 55 161 42C38 0 -6 60 41 106Z'),
        dot(207, 15, 7),
        ink('M134 39C82 70 37 127 85 204L69 214C34 133 70 71 132 36Z'),
        ink('M52 226C143 163 198 68 159 68C130 68 109 146 154 212L138 223'
            'C105 161 121 64 161 64C212 64 128 182 54 230Z'),
        ink('M124 226C201 177 226 128 215 66C212 43 232 48 233 76'
            'C236 132 197 184 124 231Z'), bearing=8)
    return t


def last():
    t = {}
    put(t, 'X', shoulder(25),
        ink('M170 5C134 85 193 118 199 200H145Q182 198 179 177'
            'C172 127 124 77 163 11Z'),
        ink('M43 178C13 172 17 201 47 201C164 201 172 11 264 19'
            'C290 21 290 -1 268 -1C171 -1 142 200 43 178Z'),
        pen('M121 95L217 95', 8),
        pen('M146 201C187 199 248 194 248 234C248 311 160 232 103 232'
            'C55 232 40 270 79 270C128 270 144 212 117 212', 3.55),
        dot(117, 212, 6.1), bearing=8)
    put(t, 'Y', shoulder(-20),
        ink('M128 4C101 76 133 132 138 128L121 140'
            'C104 112 96 40 124 3Z'),
        ink('M228 15C224 -5 245 -10 242 17C236 80 143 153 127 133'
            'Q129 203 73 201L73 198Q117 197 111 113'
            'C147 137 238 66 228 15Z'),
        ink('M115 100C144 145 192 145 193 128L196 128'
            'C193 171 136 138 115 115Z'), dot(194, 128, 6),
        pen('M81 199C128 200 208 180 208 230C208 307 104 223 69 223'
            'C14 223 1 275 81 275C137 275 167 241 146 198', 3.68), bearing=8)
    put(t, 'Z', ink(
        'M224 2C202 30 145 -4 111 -3C57 -2 39 40 71 66'
        'C94 85 126 76 142 44C113 82 69 79 69 43'
        'C69 -24 190 55 224 5Z'),
        dot(140, 46, 6.5), pen('M222 5L69 186', 4.45), pen('M116 99H185', 8),
        ink('M134 154C112 129 149 113 172 117C242 129 206 220 148 210'
            'C107 203 68 175 45 175C7 175 43 209 74 177L75 181'
            'C55 201 18 197 24 177C38 132 122 207 168 203'
            'C217 199 224 120 165 120C136 120 155 156 144 158Q138 160 134 154Z'), bearing=8)
    return t


def figures():
    t = {}
    put(t, '1', ink(
        'M25 83C12 79 24 65 39 70C64 76 88 66 99 38L102 39'
        'C93 69 42 90 25 83Z'),
        ink('M101 40L67 178Q53 244 77 244C89 244 84 232 92 232'
            'C106 232 88 261 65 244Q49 231 53 181L84 62Z'),
        pen('M15 211Q37 200 57 179', 3.1))
    put(t, '2', ink(
        'M80 55C113 71 112 116 80 141C50 163 25 164 16 211L19 211'
        'C27 167 61 164 92 140C131 111 125 64 93 46'
        'C52 61 34 78 34 103C34 133 67 140 76 112'
        'C53 132 31 80 80 55Z'),
        ink('M16 211C32 172 100 241 118 191L116 190'
            'C99 222 37 159 16 207Z'),
        pen('M108 174Q124 172 116 195', 3.25), dot(108, 176, 6.5))
    put(t, '3', ink(
        'M88 85C57 79 104 45 115 51C136 63 119 101 102 101'
        'C76 101 57 127 72 135C72 99 121 109 121 139'
        'C121 167 88 189 70 203L72 205C125 175 157 132 114 103'
        'C145 81 138 50 114 37C63 52 56 99 88 87Z'),
        dot(86, 84, 6.2), dot(76, 131, 6.2),
        ink('M50 141C22 182 83 193 88 192L103 182'
            'C55 176 63 155 54 138Z'))
    put(t, '4', ink(
        'M68 54L86 43Q75 89 33 130H114Q131 130 134 118H140'
        'Q139 141 121 142H26L25 134Q55 98 68 54Z'),
        ink('M110 47L126 37L88 184C82 211 87 226 103 219'
            'C122 211 120 236 95 234Q58 231 74 174Z'),
        pen('M50 197Q70 188 81 162', 3.5))
    put(t, '5', ink(
        'M47 47C68 55 99 63 114 45C103 74 72 74 48 63L33 113'
        'C65 70 115 99 111 145Q108 204 30 221L29 218'
        'C76 206 96 183 96 140C96 91 27 100 31 138L28 139'
        'Q24 136 25 129Z'),
        dot(39, 140, 7), pen('M27 133Q28 142 38 141', 3.15),
        ink('M14 162C18 194 50 205 61 209L43 216Q7 199 12 162Z'))
    six = combine(
        ink('M144 59C167 63 145 31 107 37C58 45 21 155 68 200L85 189'
            'C35 148 71 36 110 42C125 43 128 56 144 59Z'),
        ink('M80 137C49 108 137 56 126 131Q120 173 61 207L59 204'
            'C103 176 112 146 112 117C112 77 56 119 85 133Z'),
        dot(84, 134, 5.9))
    put(t, '6', six)
    put(t, '9', reflect(invert(six, 241), 175))
    put(t, '7', ink(
        'M46 86C13 46 56 23 89 39Q116 52 125 32'
        'C116 81 38 25 38 65Q38 72 47 80Z'),
        dot(47, 83, 6.7),
        ink('M123 41C68 107 54 243 84 219C109 200 100 241 72 228'
            'C29 208 75 90 119 44Z'),
        pen('M30 196Q50 183 68 157', 3.4))
    put(t, '8', ink(
        'M114 32C80 47 47 77 89 105C124 133 135 163 60 205L62 208'
        'C136 171 162 139 95 94C60 71 86 49 116 35Z'),
        ink('M100 41C135 72 139 87 77 108C20 127 20 175 72 200L86 190'
            'C34 165 40 127 89 107C126 92 171 72 114 33Z'))
    put(t, '0', ink(
        'M130 32C36 86 21 164 75 195L90 185C43 153 54 86 132 35Z'),
        ink('M114 42C165 75 111 176 65 198L67 201C139 164 167 67 129 34Z'))
    return t


def marks():
    t = {}
    comma = combine(
        dot(21, 190, 9.6),
        ink('M22 187C27 204 14 228 2 239L4 242Q37 218 30 187Z'))
    put(t, '.', dot(20, 191, 9.6), bearing=10)
    put(t, ',', comma, bearing=8)
    put(t, ';', comma, dot(38, 130, 9.6), bearing=8)
    for c in ('’', "'"):
        put(t, c, move(comma, 0, -156), bearing=6)
    put(t, '-', ink('M2 163L5 150H65L62 163Z'), bearing=9)
    return t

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
