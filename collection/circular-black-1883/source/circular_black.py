"""Herman Ihlenburg’s Circular Black.

Design coordinates start at the capital line. The baseline is 200.
The body of a short letter occupies the lower 120 units. The hairlines
and separate shaded strokes follow the faces of the metal type.
"""
import pathops
from fontTools.pens.roundingPen import RoundingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path

SCALE = 6
METRICS = dict(units_per_em=1920, cap_height=1200, x_height=720, ascent=1344,
               descent=-624, win_ascent=1344, win_descent=624, line_gap=84)


def ink(d):
    u = pathops.Path()
    parse_path(d, u.getPen())
    return u


def pen(d, thickness=3):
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



def bead(x, y, w=10, h=13):
    return move(ink(f'M0 {-h}L{w} 0L0 {h}L{-w} 0Z'), x, y)


def thin(x, y, X, Y, w=2.8):
    return pen(f'M{x} {y}L{X} {Y}', w)


def wave(x, y):
    return move(ink('M-23 3L-7 -11Q6 0 12 0L23 -6L24 -4L9 8'
                    'Q-2 -1 -13 0L-22 5Z'), x, y)


def skirt(x, y=0):
    return move(ink('M0 204C31 172 91 184 137 195L122 206'
                    'C71 193 26 188 1 207Z'), x, y)


def gate(x, y=0):
    return move(ink('M0 2L3 -2C15 12 34 12 34 34V198L19 202V34'
                    'C19 20 -1 22 0 2Z'), x, y)


def diagonal(x, y=0):
    return move(ink('M91 34L22 94Q-11 121 14 135L18 124Q2 115 25 96'
                    'L93 36Z'), x, y)


def crest(x, y=0):
    return move(ink('M0 29L45 2Q76 21 100 14L101 17'
                    'C73 37 65 31 34 12L1 32Z'), x, y)


def first(t):
    put(t, 'A',
        ink('M154 3C108 49 21 161 17 243Q16 254 24 254V251'
            'C12 230 51 124 154 19Z'), dot(23, 251, 6.7),
        ink('M149 13Q162 0 177 0Q164 6 164 23V175Q165 204 185 185'
            'L187 187L169 206L135 191L145 184L147 177V17Z'),
        ink('M25 114C-11 44 66 -42 110 58L122 44'
            'C65 -58 -18 52 22 116Z'),
        ink('M69 105L152 105V119H61Z'),
        ink('M32 188C61 178 89 190 101 195L113 187L115 190L90 211'
            'Q58 192 30 202Z'), dot(111, 190, 3.25))
    put(t, 'B',
        ink('M13 28L46 2Q115 72 26 195L23 194'
            'Q110 44 35 15L15 31Z'), diagonal(26, -3), thin(118, 33, 158, 3),
        rule(105, 0, 108, 195), skirt(23),
        ink('M146 13L159 2C230 52 173 78 107 124L105 120'
            'C155 85 222 63 146 13Z'),
        ink('M153 85L166 77Q246 114 183 176L145 209L142 207'
            'C205 158 232 118 153 85Z'))
    put(t, 'C', crest(52, 1),
        ink('M63 24Q72 22 71 35V139L40 171L43 173L86 137V19Z'),
        ink('M60 48C-28 112 27 192 108 209L153 180L151 177'
            'C90 227 -33 128 62 51Z'), thin(111, 9, 111, 205))
    put(t, 'D', skirt(25), thin(95, 5, 95, 195),
        ink('M11 51C61 -38 243 34 187 119L144 193L147 195L190 121'
            'C249 27 58 -58 8 49Z'),
        ink('M60 43C3 85 87 122 53 171L26 201L29 203L68 162'
            'C99 127 12 87 62 46Z'), wave(128, 102))
    put(t, 'E', crest(53), rule(119, 8, 122.5, 205),
        ink('M63 25L81 16V142L53 175L49 171L63 155Z'),
        ink('M62 51C-28 105 26 195 111 208L171 173L169 170'
            'C129 199 90 194 59 167Q6 127 65 55Z'),
        ink('M77 92H123L143 83L132 104H77Z'))
    put(t, 'F', thin(116, 12, 116, 198),
        ink('M65 98C31 59 71 5 167 15Q181 19 194 1'
            'C147 4 103 -10 70 21C48 41 39 78 63 100Z'),
        ink('M161 19Q142 28 142 43V156L103 195L105 197L155 150V37'
            'Q155 26 163 21Z'),
        ink('M10 207Q35 178 107 193L95 205Q31 188 12 209Z'),
        ink('M87 92H117V103H83Z M152 92H184L179 103H152Z'))
    put(t, 'G',
        ink('M17 112C8 153 57 216 108 209C185 198 210 123 146 77'
            'L81 112L82 115Q146 73 168 132C194 191 101 224 50 166'
            'Q15 124 34 92L68 56L66 54Q23 87 17 112Z'),
        ink('M48 12L54 5Q65 20 82 20V144L51 169L49 166L65 149V38'
            'Q65 25 48 12Z'), thin(98, 24, 98, 207),
        ink('M68 48L125 1Q139 24 160 14L162 17'
            'Q137 38 114 15L70 51Z'), wave(133, 148))
    put(t, 'H', skirt(12, 4), thin(138, 3, 138, 199),
        ink('M42 4L47 -2L79 19V157L31 199L27 198L62 162V34'
            'Q62 28 42 15Z'),
        ink('M96 28L107 14L117 24V149L70 197L67 195L100 156V33Z'),
        ink('M44 151C26 124 61 109 94 91L165 54Q247 99 187 166'
            'C147 221 149 244 162 258C167 265 162 272 158 269'
            'C129 251 148 218 184 164Q228 95 150 66L94 95'
            'C72 108 38 122 54 144Z'), dot(49, 146, 5))
    put(t, 'I', skirt(21, -1),
        ink('M54 113Q60 -2 176 16L201 1C99 -11 54 39 51 113Z'),
        thin(135, 10, 135, 197), rule(107, 95, 136, 106),
        ink('M196 5L161 41V165L125 200L128 201L175 155V35L199 6Z'))
    put(t, 'J', thin(86, 12, 86, 243), rule(54, 111, 87, 121),
        ink('M30 106C41 27 79 8 136 14L147 1C79 -5 37 22 27 106Z'),
        ink('M144 4L111 39V212L79 241L42 205L17 234L20 236L40 220'
            'L76 254L125 207V33L147 5Z'), dot(23, 238, 6))
    put(t, 'K', thin(90, 2, 90, 198),
        ink('M31 7L37 -1L66 21V153L29 193L26 191L50 157V26Z'),
        ink('M61 134L163 32L165 36L62 139Z'),
        ink('M124 24L136 14Q154 32 173 21L174 24L159 40Q143 42 124 24Z'),
        ink('M99 98L113 85C161 106 144 205 196 174L198 177'
            'L173 197C140 196 141 113 99 98Z'),
        ink('M11 207Q31 177 108 188L134 179L112 201Q35 190 11 210Z'))
    put(t, 'L', thin(93, 16, 93, 191), thin(32, 36, 134, 2),
        ink('M125 6L136 0Q151 15 178 14L155 27Z'),
        ink('M161 17L130 48V65H144V43L163 20Z'), dot(136, 64, 6),
        ink('M35 35L64 26V153L30 189L27 186L49 162V42Z'),
        ink('M22 202Q57 172 151 190L169 180L148 204'
            'Q54 184 23 205Z'))
    put(t, 'M', gate(30), thin(83, 3, 83, 196), thin(172, 1, 172, 193),
        diagonal(19, -17),
        ink('M101 24L133 2L151 21V204H137V34Q121 20 112 20Z'),
        ink('M145 52L209 1C301 69 260 123 202 195L199 192'
            'C255 119 288 70 197 15L146 56Z'),
        ink('M15 204L45 175L48 179L38 189Q78 181 99 191'
            'L116 182L118 185L94 204Q59 192 16 207Z'),
        ink('M182 203Q211 175 249 194L269 181L271 184L247 206'
            'Q213 191 183 206Z'), rule(103, 104, 172, 115), wave(210, 108))
    put(t, 'N', thin(93, 4, 93, 200), wave(132, 106),
        ink('M25 24L52 1L68 23V202H53V31Q50 19 43 13L27 27Z'),
        diagonal(13, -5), thin(104, 30, 140, 3),
        ink('M127 13L140 2Q236 70 177 146L135 199L132 197'
            'C182 136 238 77 127 13Z'),
        ink('M123 209Q152 170 191 194L207 184L209 188L189 206'
            'Q154 190 124 211Z'))


def forms():
    t = {}
    first(t)
    more(t)
    short(t)
    figures(t)
    return t


def more(t):
    put(t, 'O',
        ink('M84 0C-55 65 41 255 147 192C213 150 199 60 127 28'
            'L42 79L44 82L113 43C184 58 214 146 145 189'
            'C56 239 -40 71 86 3Z'),
        ink('M55 72Q69 67 76 81L102 154L70 190L73 192L111 153'
            'L85 71Q81 62 91 55Z'), thin(132, 43, 132, 197))
    put(t, 'P', gate(31), rule(50, 188, 65, 256),
        ink('M50 248H65Q64 266 49 274Q52 265 50 248Z'),
        thin(93, 1, 93, 273), skirt(21, 9),
        ink('M20 131C-1 109 24 98 57 70L124 1Q206 75 169 141'
            'L132 210L129 208L166 139Q192 81 113 17'
            'L59 73C36 92 13 105 29 123Z'), dot(24, 126, 6), wave(128, 121))
    put(t, 'Q', thin(131, 26, 131, 194),
        ink('M80 6C-29 55 30 244 143 192C227 146 219 48 112 -1L67 43'
            'C54 66 124 80 77 129L80 132C132 86 60 60 81 36L102 14'
            'C202 63 213 142 140 189C54 232 -21 54 82 9Z'),
        ink('M105 176Q117 156 134 173L166 211Q159 217 151 215'
            'L122 186Q113 175 105 176Z'))
    put(t, 'R', thin(93, 3, 93, 202),
        ink('M22 17L44 1L63 18V203H48V25Q44 7 25 20Z'),
        diagonal(18, -5), thin(109, 30, 148, 1),
        ink('M135 13L148 1C221 53 182 77 94 133L92 129'
            'C162 84 206 69 135 13Z'),
        ink('M124 111L139 101C173 125 159 220 195 183L197 186'
            'L173 205C146 200 152 125 124 111Z'))
    put(t, 'S', thin(169, 4, 73, 194), dot(169, 5, 5.5),
        ink('M21 239C-6 175 92 199 139 213L179 147'
            'C211 70 -9 97 76 19L90 10L147 35L174 3Q169 -1 164 2'
            'L144 24L98 0C18 61 46 84 95 94C205 117 199 115 135 200'
            'C51 175 -5 183 19 241Z'),
        ink('M47 44C-26 139 174 103 151 170L154 172'
            'C200 94 -21 118 50 46Z'),
        pen('M20 239C29 258 63 262 75 241', 3), dot(74, 242, 4.5))
    put(t, 'T',
        ink('M18 52C42 9 67 5 120 8Q164 11 179 3L169 20'
            'C107 24 53 1 20 54Z'), dot(20, 52, 3),
        thin(122, 15, 122, 206), wave(148, 104), thin(122, 118, 141, 94),
        ink('M89 15H104V138L61 170L59 167L89 142Z'),
        ink('M81 49C-10 107 50 204 127 212L181 175L179 172'
            'C109 232 -27 136 83 52Z'))
    put(t, 'U', thin(109, 13, 109, 190), wave(145, 95),
        ink('M31 67C4 13 66 9 107 20L126 0C55 -17 1 19 28 69Z'),
        dot(30, 68, 4),
        ink('M114 10C63 58 20 158 122 204L184 160L182 157'
            'L135 190C61 167 57 74 116 12Z'),
        ink('M171 8Q180 22 187 16L206 0Q195 10 195 29V176'
            'Q197 202 222 181L223 184L201 206L180 192V31Q180 25 168 10Z'))
    put(t, 'V', thin(123, 27, 123, 193), wave(166, 103),
        ink('M29 18L54 1C136 47 84 137 51 177Q76 173 148 188'
            'C214 95 212 79 165 16L76 69Q36 94 67 117L52 129'
            'Q21 99 74 66L177 0C236 64 211 96 148 206'
            'Q76 187 24 203L26 193C66 166 125 46 42 13L31 21Z'))
    put(t, 'W', gate(26), thin(79, 4, 79, 206), thin(171, 4, 171, 199),
        diagonal(9, -13), thin(100, 22, 121, 4),
        ink('M110 14L122 4L147 25V147L103 188L101 186L133 152'
            'V35Q128 24 110 14Z'),
        ink('M141 56L198 3C289 74 265 107 200 203L197 201'
            'C261 100 278 86 185 17L143 59Z'),
        ink('M94 200Q117 174 204 198L190 211Q109 187 96 203Z'),
        ink('M112 98H173V109H107Z'), wave(213, 110))
    put(t, 'X', thin(49, 187, 170, 21, 3.5),
        ink('M44 17Q61 0 113 3L101 15L171 175Q185 202 211 175'
            'L213 179L189 200Q168 211 157 185L85 22Q81 8 45 20Z'),
        ink('M170 22L181 6Q195 19 219 10L220 13Q202 31 170 22Z'),
        ink('M27 204L53 177L56 179L52 184Q84 176 111 190'
            'L130 179L132 182L106 207Q60 188 29 207Z'),
        ink('M94 88H170L162 101H85Z'))
    put(t, 'Y', thin(105, 0, 105, 199), wave(147, 105),
        gate(38), diagonal(28, 5), thin(118, 40, 165, 4),
        ink('M152 14L165 1C223 62 204 118 180 167'
            'Q162 207 138 203L139 200C178 204 226 72 152 14Z'),
        pen('M140 201C69 197 -29 191 74 263', 3.6),
        ink('M69 258L149 233Q180 244 177 265H171Q176 236 145 250'
            'L76 269L64 259Z'), dot(174, 265, 7))
    put(t, 'Z',
        ink('M52 74C20 8 144 16 189 19L205 1C143 5 9 -12 45 77Z'),
        dot(49, 75, 5.5), thin(176, 16, 54, 171, 4),
        ink('M188 14L202 7L88 190H83Z'),
        ink('M22 203Q43 170 171 188L193 151L196 154L172 205'
            'Q45 185 24 206Z'), dot(194, 148, 8.5, 10),
        ink('M88 87H121L112 100H79Z M138 87H179L171 100H132Z'))



def rising(x, y=0):
    return move(ink('M0 96L17 79Q34 94 34 106V196H23V106'
                    'Q22 99 12 88L2 99Z'), x, y)


def turn(x, y=0):
    return move(ink('M0 170H11Q8 187 26 195L40 183L42 185L21 204'
                    'Q8 191 -8 197L-10 195L0 187Z'), x, y)


def foot(x, y=0):
    return move(ink('M0 175H11V180Q11 187 22 195L33 184L35 186'
                    'L17 204L0 190Z'), x, y)


def eye(x=0, y=0):
    return move(ink('M52 79C-13 129 4 182 43 206L75 181L73 179'
                    'L51 196C6 161 12 119 54 81Z'), x, y)


def peak(x, y=0):
    return move(ink('M0 118L38 79Q57 105 59 114V189H48V116'
                    'Q45 107 31 91L2 120Z'), x, y)


def short(t):
    put(t, 'a', eye(),
        ink('M43 90L52 83L81 101V190H70V110Z'), foot(70))
    put(t, 'b', ink('M19 184Q29 184 45 204Q28 190 10 196Z'),
        ink('M19 188V42C19 -17 75 -4 73 39Q72 59 59 83'
            'C120 133 81 179 45 204L19 190L30 180L51 195'
            'C81 177 98 128 53 94L30 132V191Z'
            'M30 122C54 86 63 55 62 39Q62 9 46 9'
            'Q30 9 30 41Z'))
    put(t, 'c',
        ink('M10 151C10 114 39 97 51 78Q64 98 83 92'
            'Q71 113 58 105Q39 93 32 111C3 144 43 204 81 177'
            'L83 180L54 202Q10 187 10 151Z'))
    put(t, 'd',
        ink('M11 48L24 36C104 83 99 165 51 203L17 186V113L64 87'
            'Q45 62 11 48Z M29 176L56 194C90 165 82 113 65 90'
            'L29 115Z'))
    put(t, 'e', eye(-6), thin(18, 166, 69, 128),
        ink('M35 91L44 82L72 127L62 134Z'))
    put(t, 'f', turn(23, -1),
        ink('M23 190V65Q22 40 11 42L12 39Q22 39 27 52'
            'Q31 34 48 15L64 32L55 42L42 25Q34 35 34 58V190Z'),
        ink('M12 91H54L49 98H7Z'))
    put(t, 'g', eye(1, -2),
        ink('M43 87L56 75L83 97V188C83 215 117 235 72 264'
            'Q36 254 4 261L73 178L75 181L19 250Q37 246 78 254'
            'C103 236 70 221 70 190V106Z'))
    put(t, 'h', turn(20), thin(9, 142, 31, 115),
        ink('M20 190V44C20 -10 77 1 70 52Q68 65 61 86'
            'C100 117 91 154 72 202Q54 252 28 252L28 248'
            'Q51 248 68 201C80 169 91 128 52 95L31 119V190Z'
            'M31 114Q59 82 59 45C59 -4 31 3 31 41Z'),
        dot(28, 250, 3.1))
    dab = ink('M16 30L25 19C39 25 37 39 17 50L16 48Q31 35 16 30Z')
    head = ink('M4 95L18 81Q32 93 45 88L32 100V188H21V103Q19 88 6 97Z')
    put(t, 'i', dab, head, turn(21))
    put(t, 'j', dab, head, ink('M21 181H32Q61 242 24 253'
                               'L22 250Q52 237 21 201Z'), dot(23, 251, 3.9))
    put(t, 'k', turn(20), thin(9, 130, 30, 111),
        ink('M20 189V43Q20 30 9 26Q18 22 24 32Q28 14 46 10L47 13'
            'Q31 18 31 43V189Z'), thin(29, 112, 63, 86),
        ink('M51 94L65 83Q80 94 103 95L29 158L27 156L90 103Z'),
        ink('M57 135L66 126Q80 132 87 169Q92 206 109 185L111 187'
            'L94 204C72 197 82 148 57 135Z'))
    put(t, 'l', turn(21), thin(9, 152, 32, 118),
        ink('M21 189V38C21 -17 95 -4 32 127V187Z'
            'M32 119C77 6 32 -5 32 36Z'))
    put(t, 'm', rising(7), peak(36), peak(90), foot(138), bead(35.5,191,10,10))
    put(t, 'n', rising(7), peak(36), foot(84), rule(30, 191, 41, 202))

    put(t, 'o', eye(),
        ink('M43 88L51 81L80 101V179L49 202L46 199L69 180V111Z'))
    put(t, 'p',
        ink('M8 99L26 80Q39 93 39 108V250H28V109Q28 102 19 92L10 101Z'),
        ink('M35 122L72 79Q117 124 89 164L67 201L12 183L16 174L69 192'
            'Q115 132 65 92L36 126Z'))
    put(t, 'q', eye(12),
        ink('M52 89L64 79L92 100V250H80V110Z'), bead(86, 244, 9, 9))
    put(t, 'r', rising(3), turn(26),
        ink('M33 128L65 80L79 106L89 97L91 99Q58 129 66 138'
            'L63 141Q55 130 72 114L59 94L34 133Z'), dot(66, 137, 4.8))
    put(t, 's',
        ink('M13 198L92 95L95 96L22 190Q43 184 74 195'
            'C115 157 93 147 62 134L72 120Q135 146 68 205Q33 192 8 202Z'),
        ink('M45 162L22 145V111L62 80Q88 104 107 81L109 83'
            'Q89 116 53 91L33 112V139L51 154Z'))
    put(t, 't', turn(20),
        ink('M20 190V98H5L9 92H20L54 37L57 39L31 86V92H59'
            'L54 99H31V190Z'))
    put(t, 'u', foot(82),
        ink('M7 100L25 81L36 98V178L53 194L84 163L86 165'
            'L47 206L25 186V109Q25 100 19 92L9 102Z'),
        ink('M76 94L87 81L99 94L93 99V190H82V100Z'))
    put(t, 'v',
        ink('M50 63C25 50 1 71 22 107L63 80C112 132 73 156 52 204'
            'Q31 193 10 203L9 201C54 148 -27 90 15 64Q34 48 51 60Z'
            'M24 110Q43 153 21 191Q38 184 56 194'
            'Q86 131 54 91Z'), dot(50, 62, 3.2))

    put(t, 'w',
        ink('M8 99L27 81Q41 90 43 110L54 179L70 194L99 165L101 167'
            'L65 205L43 185L29 103L20 92L10 101Z'),
        ink('M37 115L79 80Q92 91 94 114L104 179L125 194'
            'Q187 141 128 91L92 123L90 120L136 79'
            'C184 129 169 159 118 205L92 184L80 105L71 92L39 118Z'),
        thin(28, 197, 49, 175))
    put(t, 'x',
        ink('M4 95Q18 70 39 95Q50 116 74 85Q79 78 88 92L76 103'
            'Q66 95 47 113V180Q63 199 79 180L81 183L57 205'
            'Q44 193 28 195L35 184V110Q24 81 6 97Z'),
        ink('M20 138L28 129Q43 135 56 129L62 136L55 144L28 145Z'),
        pen('M33 193C-15 205 13 278 56 253Q68 246 64 236', 3.4),
        dot(63, 237, 6.7))
    put(t, 'y',
        ink('M15 102L32 80L47 99V176L68 190'
            'Q129 130 82 92L43 122L41 120L90 80'
            'Q132 127 90 170L44 243L92 245L100 230L102 231'
            'L95 255L34 254L66 200L35 184V110L26 92L17 104Z'))
    put(t, 'z',
        ink('M13 107Q22 72 78 89L93 79L96 82L27 144'
            'C75 120 110 169 77 203L35 241Q24 255 43 256'
            'L40 263Q13 253 33 237L75 198Q92 155 45 150L9 157L8 154'
            'L74 98Q22 90 16 108Z'), dot(41, 256, 6.4))
    bridge = ink('M42 86L54 77L82 102V174L109 195L140 182L142 185'
                 'L102 205L69 184V111Z')
    put(t, 'æ', eye(), bridge,
        ink('M77 102L115 79L138 125L106 149L104 146L126 129L107 91L79 106Z'))
    put(t, 'œ', eye(), bridge, thin(79, 151, 127, 127),
        ink('M77 102L115 79L138 123L126 131L107 91L79 106Z'))


def figures(t):
    put(t, '1',
        ink('M10 87Q32 85 47 66V174Q47 193 61 190L62 193'
            'C29 194 43 219 19 222L19 219Q36 218 36 194V84'
            'Q26 89 10 90Z'), dot(18, 216, 6))
    put(t, '2',
        ink('M29 114C33 41 156 59 85 138L30 180L92 178L110 164'
            'L112 166Q79 197 91 210H85Q76 200 88 189H15'
            'L79 138C126 86 51 39 32 114Z'),
        dot(30, 114, 4.3), dot(88, 210, 6.3))
    put(t, '3',
        ink('M11 99C29 34 130 77 52 125C108 130 102 213 31 206'
            'C-13 201 -2 146 33 168L28 177C9 158 -9 198 31 202'
            'C86 208 110 126 28 138L28 135C103 104 36 35 14 99Z'),
        dot(30, 173, 5.8))
    put(t, '4',
        ink('M33 105L47 89C68 110 43 139 26 185H110V195H18'
            'Q41 141 49 119Q51 98 33 105Z'),
        ink('M84 80L95 69V218L84 225Z'))
    put(t, '5',
        ink('M32 72H90Q84 82 73 82H35V117'
            'C121 126 96 220 38 210Q5 203 1 171L4 170'
            'C18 226 87 210 82 167Q80 134 32 128Z'))
    six = ink('M73 39C12 59 -1 158 34 190C74 222 118 133 70 102'
              'Q42 84 23 126Q27 62 74 42Z'
              'M23 139C33 94 81 79 80 145C79 212 21 215 23 139Z')
    put(t, '6', six)
    put(t, '7',
        ink('M5 93L26 62L28 64L23 74H89L22 223L9 224'
            'L80 84H20L8 96Z'))
    put(t, '8',
        ink('M30 61C50 41 79 46 96 73L54 106'
            'C83 128 107 143 95 177C78 217 9 205 12 160'
            'Q13 143 45 114Q5 82 30 61Z'
            'M51 104L85 76C55 26 1 67 51 104Z'
            'M47 116C-42 194 82 229 90 171C92 151 72 135 47 116Z'))
    put(t, '9', reflect(invert(six, 267), 98))
    put(t, '0',
        ink('M50 67C103 67 103 201 50 201C-4 201 -4 67 50 67Z'
            'M50 70C12 70 12 198 50 198C88 198 88 70 50 70Z'))
    put(t, '&',
        ink('M84 71C129 73 84 30 64 70Q59 80 72 99L130 190L151 178'
            'L153 181L124 202L60 98C36 55 98 33 109 62Q116 83 85 79Z'),
        ink('M58 92Q47 81 34 81V77Q46 77 57 83Z'),
        ink('M71 106C15 135 19 157 68 191L129 133Q156 104 128 117L126 111'
            'Q133 97 146 109Q153 118 131 135L61 203'
            'C2 161 4 139 69 103Z'), dot(129, 114, 5))
    put(t, '$', thin(60, 40, 60, 244), thin(80, 40, 80, 244),
        ink('M103 113Q94 104 106 97L61 78C-39 113 210 126 84 188'
            'L69 196L31 176Q21 180 22 190L19 191Q14 178 38 167L77 188'
            'C195 132 -61 128 62 74L73 69L118 94Q95 106 107 111Z'),
        dot(104, 113, 5), dot(21, 191, 5.8))
    put(t, '.', bead(0, 185, 10, 17))
    put(t, ',', bead(0, 185, 10, 17),
        ink('M-2 189H3Q-1 228 -16 236L-18 234Q-4 222 -2 189Z'))
    for mark in "'’":
        put(t, mark, ink('M1 41L15 26L26 35Q22 61 -9 72L-10 69Q22 51 1 41Z'))
    put(t, '·', bead(0, 133, 10, 16), bearing=10)
    put(t, '⁘', bead(0, 99, 7.7, 11), bead(0, 151, 7.7, 11),
        bead(19.5, 125, 7.7, 11), bead(-19.5, 125, 7.7, 11), bearing=9)
    put(t, '-', ink('M14 121H54L47 135H7Z M8 140H48L41 154H1Z'), bearing=8)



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
