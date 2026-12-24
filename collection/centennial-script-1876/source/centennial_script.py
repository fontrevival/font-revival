"""Centennial Script from Peter A. Jordan’s engraved designs.

Drawing coordinates run down the specimen, from the cap line at zero
to the baseline at 200. Joining hairlines meet at 146.
"""
import pathops
from fontTools.pens.roundingPen import RoundingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path

SCALE = 6
METRICS = dict(units_per_em=1920, cap_height=1200, x_height=618, ascent=1480,
               descent=-655, win_ascent=1480, win_descent=655, line_gap=54)


def ink(d):
    u = pathops.Path()
    parse_path(d, u.getPen())
    return u


def pen(d, thickness=2.25):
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


def shoulder(x=0):
    return move(together(
        pen('M0 146C14 121 28 99 47 98'),
        ink('M45 97H59C45 127 29 169 19 200H3C17 166 31 129 45 97Z')), x)


def head(x=0):
    return move(together(
        ink('M62 45Q75 43 82 37C71 57 56 95 43 127L15 200H-1'
            'C17 156 48 84 62 45Z'),
        pen('M38 48Q65 47 80 39'),
        pen('M0 146Q46 83 68 44')), x)


def finish(x=0):
    # The right side of an arch. The last stroke doubles back into a point.
    return move(together(
        ink('M90 98L105 97C88 131 60 189 73 199'
            'C50 187 75 135 90 98Z'),
        pen('M70 196L73 199C82 195 102 161 111 146')), x)


def arch(x=0):
    return move(pen('M24 165C47 119 77 98 101 98'), x)


def teardrop(x=0):
    return move(ink('M38 79C50 73 55 65 54 56C52 45 58 38 64 38'
                    'C76 38 66 69 38 81Q35 81 38 79Z'), x)


def lower_case():
    forms = {}

    def add(c, width, *items):
        forms[c] = width, together(*items)

    bowl = ink('M55 98C19 124 15 189 39 187Q44 187 50 181Q39 195 27 201'
               'C-2 186 14 124 55 98Z')
    lead = pen('M0 146C13 124 44 97 63 97')
    return_line = pen('M35 195Q52 182 77 134')
    add('a', 110, lead, bowl, return_line, pen('M63 97Q82 95 78 124'), finish(-1))
    add('d', 110, lead, bowl, return_line,
        pen('M63 97L97 97M87 49Q113 48 127 38'),
        ink('M110 46Q120 44 130 36C95 113 58 187 73 199'
            'C48 183 84 124 110 46Z'),
        pen('M68 192L73 199C81 196 100 163 110 146'))
    add('c', 82,
        pen('M0 146C16 119 41 97 63 97C77 97 80 107 76 116'),
        ink('M57 97C29 109 -11 183 27 201Q41 198 58 183'
            'C11 208 38 114 57 97Z'),
        pen('M35 197C55 189 73 162 82 146'),
        ink('M78 109C76 121 66 115 60 124C48 142 72 142 78 109Z'))
    add('e', 82,
        pen('M0 146C18 119 44 98 62 98'),
        ink('M60 98C29 109 -12 184 25 201Q42 199 56 184'
            'C13 205 18 124 60 98Z'),
        ink('M21 162C51 152 84 98 62 99L62 97'
            'C99 94 68 150 21 164Z'),
        pen('M31 199Q60 186 82 146'))
    add('i', 65, pen('M0 146C12 124 30 97 52 98'),
        ink('M42 98L57 97C43 126 9 191 21 199C-3 189 26 142 42 98Z'),
        pen('M18 195L21 199C33 195 55 164 65 146'), teardrop())
    add('j', 62, pen('M0 146C12 124 30 97 52 98'),
        ink('M42 98L57 97C8 197 43 209 -6 247Q-10 250 -7 245'
            'C25 211 -9 204 42 98Z'),
        pen('M18 191Q38 186 62 146'), teardrop())
    add('n', 111, shoulder(), arch(), finish())
    add('m', 158, shoulder(), arch(),
        ink('M90 98L105 97C92 123 71 176 64 200H48C59 168 79 127 90 98Z'),
        arch(47), finish(47))
    add('h', 111, head(), arch(), finish())
    add('b', 108, pen('M0 146C21 111 49 69 65 47M32 51Q61 48 76 39'),
        ink('M60 47Q70 45 78 36C39 120 -8 205 42 184L39 201'
            'C-20 183 32 119 60 47Z'),
        pen('M19 158C30 128 59 94 75 98Q87 101 86 125'),
        ink('M19 184C54 194 89 139 85 109C97 139 73 187 39 201Q26 197 19 184Z'),
        pen('M39 200C74 192 98 163 108 146'))
    for c in 'lt':
        bar = () if c == 'l' else (ink('M15 96H68L66 101H13Z'),)
        y = 8 if c == 't' else 0
        add(c, 63,
            pen(f'M0 146C28 105 46 74 62 {47+y}M31 {50+y}Q60 {49+y} 75 {38+y}'),
            ink(f'M59 {47+y}Q69 {44+y} 77 {37+y}C54 89 7 187 23 199'
                f'C-4 183 33 117 59 {47+y}Z'),
            pen('M20 195L23 199C34 194 53 163 63 146'), *bar)
    left = together(pen('M0 146C15 119 30 98 48 98'),
                    left_sweep())
    add('u', 108, left, pen('M26 199C42 191 71 141 87 105'), finish(-3))
    v_tip = together(
        ink('M87 152C79 125 92 95 101 96C113 98 97 132 87 152Z'),
        pen('M26 199C44 195 68 166 90 141M86 136C84 188 109 161 118 146'))
    add('v', 118, left, v_tip)
    add('w', 166, shoulder(), arch(), move(left_sweep(), 48), move(v_tip, 48))
    return forms


def left_sweep():
    return together(ink('M41 98L57 97C41 131 11 186 26 199C-1 191 26 139 41 98Z'),
                    pen('M22 194L26 199'))


def oval():
    # The shade runs across the crown and foot of the bowl.
    return together(
        ink('M8 159C8 124 35 102 64 95C110 131 65 195 28 199Q8 189 8 159Z'
            'M10.5 159C10.5 177 18 190 36 184C59 176 79 144 78 124'
            'C77 90 10.5 119 10.5 159Z'),
        pen('M0 146C14 121 38 101 62 97'))


def lower_two():
    forms = {}

    def add(c, width, *items):
        forms[c] = width, together(*items)

    add('o', 92, oval(), pen('M32 196C51 194 76 176 92 146'))
    add('g', 92, oval(), pen('M32 196C51 194 76 176 92 146'),
        pen('M73 105C52 66 84 45 91 63M41 142L15 215'
            'C62 181 93 252 30 242'),
        ink('M71 68C72 48 96 48 92 71C84 59 76 61 71 68Z'),
        ink('M-31 251Q-25 238 -17 227C3 224 20 244 50 240'
            'C22 254 -9 231 -31 251Z'))
    add('f', 88, pen('M0 146C13 124 43 111 34 129M33 121'
                     'C8 151 40 211 88 146M64 100C74 61 88 31 105 40'),
        ink('M105 38C114 37 111 66 99 66C88 66 92 51 105 38Z'),
        ink('M45 96H93L92 101H44Z'),
        ink('M74 69C53 128 45 204 20 250L1 251C31 200 49 134 74 69Z'),
        ink('M32 120C40 116 42 133 23 143Q18 130 32 120Z'))
    add('k', 116, head(),
        pen('M20 175C61 95 107 79 96 113M21 175C35 153 48 141 62 139'),
        ink('M98 101C102 128 75 135 80 120Q82 115 98 101Z'),
        ink('M56 139C99 129 57 188 71 199C38 192 88 135 56 141Z'),
        pen('M68 196L71 199C85 197 107 162 116 146'))
    add('p', 106,
        pen('M0 146L65 45M34 58Q60 51 75 37M28 146'
            'C58 85 89 72 92 123M50 198Q83 192 106 146'),
        ink('M76 36C57 86 8 198 -5 249L-23 251'
            'C5 194 55 77 73 38Z'),
        ink('M28 185C61 195 96 140 90 110C104 152 74 192 50 199'
            'Q38 191 28 185Z'),
        pen('M17 180L37 189'))
    add('q', 105, pen('M0 146C26 108 80 62 74 132M26 195'
                      'Q50 193 76 133M49 218Q88 178 105 146'),
        ink('M65 95C21 110 -6 178 25 198Q42 195 53 175'
            'C17 213 15 127 65 95Z'),
        ink('M85 97H101C80 144 55 205 41 248L25 251Z'))
    add('r', 102, shoulder(),
        ink('M57 142C64 112 80 89 88 96C98 105 77 127 57 142Z'),
        pen('M26 165C40 148 64 138 77 122M64 127C45 167 69 201 102 146'))
    add('s', 87,
        pen('M0 146L72 45M27 160C-5 151 -14 200 14 200'
            'C46 200 74 168 87 146'),
        ink('M32 100Q48 77 57 67C26 110 77 100 59 160'
            'Q47 198 14 200C46 194 61 132 32 100Z'),
        ink('M3 170C21 134 40 164 22 164Q13 161 3 170Z'))
    add('x', 120,
        pen('M0 146C20 110 67 71 59 130C52 170 31 201 14 201'
            'C-14 201 14 159 21 181M48 164C62 112 109 73 109 115'
            'M65 201C82 199 108 169 120 146'),
        ink('M29 111Q44 98 56 96Q71 106 53 152C58 119 49 108 29 111Z'),
        ink('M53 152Q52 197 85 188Q70 203 57 202Q47 183 53 152Z'),
        ink('M32 145H76L75 150H31Z'),
        ink('M21 175C28 190 13 184 4 193Q8 170 21 175Z'),
        ink('M110 108C107 134 84 136 91 119Q94 112 110 108Z'))
    add('y', 113, pen('M0 146C15 119 30 98 48 98'), left_sweep(),
        pen('M26 199C42 190 70 147 87 105M69 203Q103 188 113 146'),
        ink('M88 97H105C57 206 89 192 66 229C47 259 -5 254 -5 233'
            'C-5 220 13 215 24 233C12 226 -2 228 -2 235C-2 251 46 252 56 229'
            'C68 200 37 209 88 97Z'))
    add('z', 109, pen('M0 146L47 98M-1 200L93 107'),
        ink('M34 111L47 96C55 112 78 120 98 101Q77 136 34 111Z'),
        ink('M22 146L71 143L68 152L20 155Z'),
        ink('M7 191L28 168C27 191 54 196 74 181Q50 202 34 201Q20 191 7 191Z'))
    return forms


def caps():
    forms = {}

    def add(c, width, *items):
        forms[c] = width, together(*items)

    add('A', 224,
        ink('M49 136C13 138 27 189 74 174C106 163 119 119 131 83'
            'C144 44 168 -25 220 11Q211 26 207 45C205 2 157 16 134 84'
            'C121 122 88 217 28 197C-3 185 6 137 49 136Z'),
        ink('M143 200L169 200C177 141 203 72 231 18'
            'C197 71 159 166 143 200Z'),
        ink('M77 117L81 126Q135 103 195 87L196 84Q148 99 77 117Z'))
    add('B', 211,
        pen('M69 116C-15 112 -8 219 75 193C154 169 127 73 189 25'
            'M139 73L216 0'),
        ink('M12 143C29 112 61 98 82 113L72 121Q42 111 12 143Z'),
        ink('M130 85C84 35 157 -22 203 8C243 34 190 104 165 95L167 87'
            'C192 99 232 33 201 10C169 -14 103 34 130 85Z'),
        ink('M107 126C82 141 108 204 168 175C199 160 199 108 180 89L183 88'
            'C219 132 178 201 123 201C78 201 65 143 107 126Z'))
    add('C', 172,
        pen('M13 204L145 27'),
        ink('M102 84Q118 60 127 51C106 86 136 108 163 66C193 19 162 -24 112 15'
            'C46 65 11 222 104 182Q141 172 169 132'
            'C136 199 46 231 30 164C17 107 66 44 111 13C170 -28 193 27 165 67'
            'Q134 120 102 84Z'))
    add('D', 181,
        pen('M48 118Q105 94 138 40'),
        ink('M51 106C15 26 111 -30 162 18C216 69 120 249 68 191Q54 175 71 144'
            'C58 190 97 211 128 178C166 138 194 52 159 20C118 -4 36 54 51 106Z'),
        ink('M18 200L44 198C70 154 105 85 139 39Q149 25 134 31'
            'C120 39 65 163 18 200Z'))
    add('G', 172,
        pen('M22 143L139 33'
            'M49 105C52 160 145 105 163 81'),
        ink('M50 107C48 46 139 -4 160 38L180 12C140 -26 37 42 48 107Z'),
        ink('M165 76C148 77 141 97 138 123C128 189 47 191 9 169'
            'C29 222 118 211 138 132C146 99 168 95 165 76Z'))
    add('H', 249,
        pen('M105 67Q147 52 179 24M167 35C144 91 123 184 74 192'),
        ink('M160 48C169 16 176 0 188 0C204 0 184 27 168 36Z'),
        ink('M14 154C30 195 105 192 136 115'
            'C110 206 24 225 14 154Z'),
        ink('M159 200H186C183 133 225 31 236 29C268 18 266 -17 242 5'
            'C218 26 174 132 159 200Z'),
        ink('M75 113L82 126Q124 109 202 85L203 82Q144 99 75 113Z'))
    add('I', 204,
        pen('M165 104Q191 130 203 108'),
        ink('M83 99L73 111C18 92 -13 172 54 184C124 197 215 98 199 20'
            'C191 -20 151 46 170 108C142 44 176 -19 196 6'
            'C232 43 156 211 67 201C-25 191 7 75 83 99Z'),
        ink('M119 110Q138 90 166 102L166 105Q140 103 130 116Z'))
    add('P', 179,
        ink('M7 160C26 194 98 192 125 127C137 97 143 56 176 10'
            'C143 60 144 94 128 130C88 227 11 209 7 160Z'),
        pen('M63 153C108 132 132 60 187 0M115 78'
            'C70 106 137 145 166 90M68 62Q108 27 108 4'
            'M72 60C107 13 118 5 143 5'),
        ink('M83 46C121 -11 188 -19 190 43C192 90 157 117 129 120'
            'C158 110 178 71 164 36C151 5 113 6 83 46Z'),
        ink('M99 104Q85 85 117 78Q95 88 99 104Z'))
    return forms


def caps_two():
    forms = {}

    def add(c, width, *items):
        forms[c] = width, together(*items)

    add('E', 158,
        pen('M128 54L163 0M62 33Q55 55 61 73Q121 91 98 68'
            'C80 48 -6 95 13 162Q17 176 28 184M51 157L109 108'),
        ink('M59 47C65 -20 135 17 163 0L144 28Q70 4 59 47Z'),
        ink('M83 133L109 108C160 131 106 211 45 199Q16 192 12 155'
            'C29 236 152 151 96 131Z'))
    add('K', 252,
        pen('M82 125Q141 78 165 28M177 199Q212 147 242 135'
            'M146 101C176 40 237 2 252 5'),
        ink('M25 162C61 216 127 152 139 90C149 39 166 0 181 0'
            'C198 0 170 34 158 39Q153 49 145 92C126 203 44 224 25 162Z'),
        ink('M210 28C235 3 250 -7 277 6Q267 21 265 38Q263 -1 210 28Z'),
        ink('M138 114C175 47 235 122 185 200H154C202 149 202 53 138 114Z'))
    add('L', 186,
        pen('M32 117Q100 98 161 38M94 80C79 127 47 173 20 194'
            'M115 199C138 169 164 183 186 146'),
        ink('M84 109C116 -86 264 36 165 56C209 17 126 -18 95 86Z'),
        ink('M18 199C15 185 26 176 52 166C92 143 123 142 136 174'
            'L115 201C112 153 70 154 49 171Q35 192 18 199Z'))
    add('M', 251,
        pen('M85 69Q123 31 187 10M182 12C152 45 112 220 28 178'
            'M158 140C176 91 211 47 247 28M187 10Q169 33 162 88'),
        ink('M17 164C80 208 108 154 140 84C110 179 54 244 17 164Z'),
        ink('M101 55Q125 25 187 9Q175 22 168 35Q139 35 101 55Z'),
        ink('M187 9C156 82 170 180 137 203C125 180 159 129 161 88Q166 38 187 9Z'),
        ink('M236 31L262 19C217 105 196 183 218 199'
            'C190 190 193 101 236 31Z'),
        pen('M213 193L218 199Q226 193 251 146'))
    add('O', 176, pen('M56 170L121 71'),
        ink('M146 0C219 58 125 229 62 197C17 174 45 59 125 29Q135 50 142 77'
            'C108 14 4 171 63 194C126 223 213 44 129 9Z'))
    add('S', 190,
        pen('M130 74L188 3M65 165L95 120'),
        ink('M29 170C-12 104 74 81 96 121L77 143C67 94 4 128 32 169'
            'C57 227 145 185 116 117C101 82 51 74 83 24'
            'C101 -3 148 -9 178 13L148 51C151 -3 95 1 82 33'
            'C63 77 107 79 124 111C164 185 49 235 29 170Z'))
    add('T', 194,
        pen('M76 131Q102 113 129 70M162 42L194 0'),
        ink('M82 93C75 17 128 -8 194 1L176 26C132 6 95 18 94 57Q94 86 82 93Z'),
        ink('M48 120C-3 114 7 189 62 179C126 168 125 24 159 12'
            'C128 30 149 187 67 199C-6 207 -10 102 48 120Z'))
    add('U', 204,
        pen('M25 35Q80 26 100 4M25 196L35 199C82 198 116 107 145 62'
            'M110 200C144 184 175 183 204 146'),
        ink('M60 27Q78 25 101 3C62 69 -16 194 38 199'
            'C-8 214 17 108 60 27Z'),
        ink('M110 201Q106 138 142 67C171 10 184 11 184 28'
            'C184 47 158 37 146 66C130 108 122 155 133 189Z'))
    add('V', 165,
        pen('M22 54Q61 36 85 4M55 200C69 151 101 98 157 55'),
        ink('M85 4C117 68 34 130 57 197L54 203C17 151 100 72 71 18Z'),
        ink('M79 146Q106 82 158 40L175 64Q136 59 79 146Z'))
    add('W', 227,
        pen('M20 45Q67 33 91 0M90 0C81 78 76 134 32 193'
            'M40 192L164 9M163 10C149 39 141 74 136 102M126 158Q154 118 173 106'),
        ink('M19 42Q59 31 91 0L83 27Q57 36 19 46Z'),
        ink('M89 4C80 86 71 136 39 200L6 201Q70 138 89 4Z'),
        ink('M164 9C133 67 147 189 105 202C105 161 125 159 132 117Q136 53 164 9Z'),
        ink('M149 130Q175 94 207 61L220 88Q189 81 149 130Z'))
    return forms


def caps_three():
    # The ordinary letters F J N Q R X Y Z on Jordan's plate. The light strokes
    # can also be followed through the borders of the engraved initials.
    forms = {}

    def add(c, width, *items):
        forms[c] = width, together(*items)

    add('F', 204,
        pen('M64 79Q96 46 97 19M108 81L177 31M139 101L177 81M9 150Q10 130 34 127'),
        ink('M66 76Q126 -42 207 26Q145 -1 66 76Z'),
        ink('M88 112Q126 111 151 92L149 102Q116 122 88 121Z'),
        ink('M151 143Q133 95 175 85C154 99 154 127 151 143Z'),
        ink('M64 120C50 130 6 124 10 155C15 186 78 195 112 139'
            'C131 107 132 54 171 16L180 27C116 78 161 194 61 199'
            'C-32 204 10 91 64 120Z'))
    add('J', 198,
        pen('M100 175C119 151 175 143 197 85M135 97Q160 115 197 85'),
        ink('M137 100C99 82 155 3 200 4C153 16 114 75 141 101Z'),
        ink('M201 3C156 48 159 261 55 249Q21 245 12 210'
            'C44 239 105 229 136 150C153 106 169 34 201 3Z'))
    add('N', 240,
        pen('M94 92Q157 85 187 48M164 166Q181 126 207 98M185 43Q174 60 171 94'),
        ink('M13 160C67 221 133 145 174 59C190 25 199 5 212 3'
            'C226 0 203 31 181 53C128 166 70 250 13 160Z'),
        ink('M181 49C163 93 184 161 154 203C140 164 166 155 168 116Q171 74 181 49Z'),
        ink('M175 136Q206 83 235 68L252 89Q221 88 175 136Z'))
    add('Q', 158,
        pen('M98 64L45 104M54 45C90 -14 178 -13 143 70'
            'M91 201Q116 172 137 166'),
        ink('M81 16C28 61 32 100 76 80L45 106C18 89 16 51 81 16Z'),
        ink('M7 184Q90 142 145 66Q126 124 26 201Z'),
        ink('M28 183Q102 125 116 177L93 201Q101 147 28 183Z'))
    add('R', 213, pen('M85 136L186 26M154 85Q162 118 160 164M158 200L194 178M34 194Q55 206 91 187'),
        ink('M116 89C71 38 186 -38 218 23C238 63 200 106 155 92'
            'L156 88C198 106 235 59 215 23C187 -21 96 41 116 89Z'),
        ink('M83 112C51 152 27 105 15 155C4 198 83 233 132 131'
            'C150 93 153 59 184 27C149 81 156 209 56 201'
            'C-29 193 22 83 83 112Z'),
        ink('M155 89C175 114 153 185 194 178L159 201Q153 183 155 89Z'))
    add('X', 224,
        pen('M72 76Q122 -1 144 5M134 176L138 196Q158 168 191 154'),
        ink('M61 82Q84 38 119 20Q92 44 73 83Z'),
        ink('M136 6C205 -10 116 139 139 197C97 126 200 1 136 6Z'),
        ink('M46 127C5 136 10 176 51 177C116 178 154 56 212 20L229 46'
            'C166 26 108 201 43 201C-7 201 -6 126 46 127Z'),
        ink('M108 113Q175 94 206 75L210 91Q143 102 106 119Z'),
        ink('M154 178L199 145L208 155Z'))
    add('Y', 188,
        pen('M72 1Q110 37 157 0M66 187Q108 213 164 100'),
        ink('M91 14L139 11C97 79 54 136 69 190'
            'C33 148 89 60 101 32Z'),
        ink('M9 206C51 252 130 243 149 120C154 87 180 50 192 66'
            'C202 79 159 93 153 121C130 269 40 280 9 206Z'))
    add('Z', 213,
        pen('M70 82Q98 62 129 0M64 168L226 7M122 199Q143 164 184 151'),
        ink('M126 5Q170 65 226 5Q196 74 110 35Z'),
        ink('M73 116Q126 109 183 85L180 104L70 123Z'),
        ink('M7 193C33 160 83 132 146 170L123 201C86 139 43 192 17 201Z'))
    return forms


def figures():
    forms = {}

    def add(c, *items):
        p = together(*items)
        left, _, right, _ = p.bounds
        forms[c] = 130, move(p, 65 - (left + right) / 2)

    add('1', pen('M9 145Q63 115 81 69'),
        ink('M8 200Q62 134 80 71C83 45 101 47 91 65Q77 86 36 200Z'))
    add('2', pen('M60 78C112 13 182 97 57 153'
                 'Q30 167 17 185M63 199Q79 175 106 162'),
        ink('M81 58C54 84 76 113 89 81C86 142 13 119 81 58Z'),
        ink('M9 200Q19 153 82 180L64 201C57 178 24 166 17 200Z'))
    add('3', pen('M43 106Q87 75 86 55M62 120L119 67'
                 'M78 113C124 100 55 232 21 188Q11 174 17 161'),
        ink('M75 76L86 54Q100 83 135 55Q121 89 75 76Z'),
        ink('M60 121Q69 109 85 111Q67 121 60 121Z'),
        ink('M17 183C-3 133 85 117 48 172C50 146 11 153 17 183Z'))
    add('4', pen('M59 74L92 56M36 177C52 168 99 168 110 192M67 249L124 101'),
        ink('M34 179Q88 88 75 66L94 54Q92 100 37 179Z'),
        ink('M68 246L87 196Q85 222 103 221Q81 225 68 246Z'),
        ink('M41 173Q31 195 10 200Q7 186 41 173Z'),
        ink('M90 179Q116 181 113 198Z'))
    add('5', pen('M40 107Q74 86 86 53M43 105C120 96 81 209 28 199'
                 'C3 194 6 157 22 147'),
        ink('M74 76L86 53Q92 80 111 97Q103 96 74 76Z'),
        ink('M40 108Q43 98 61 100Q51 113 40 108Z'),
        ink('M10 174C11 128 66 150 30 176C92 154 8 100 10 174Z'))
    add('6', pen('M120 16Q55 58 32 124M44 161'
                 'C32 124 97 45 89 116C83 173 35 193 26 190'),
        ink('M123 14C46 54 -16 172 19 197Q46 211 80 153'
            'C30 230 -16 106 123 14Z'))
    add('7', pen('M7 126Q45 91 55 54M99 70Q80 85 6 215'),
        ink('M45 75L54 55C68 80 99 83 113 54Q102 102 45 75Z'),
        ink('M4 217Q17 178 48 145Q29 175 40 193Q22 192 4 217Z'),
        ink('M50 115L54 111L79 128L75 133Z'))
    add('8', pen('M122 44C105 -8 18 32 54 99C78 143 46 202 20 196'
                 'C-20 187 3 144 50 119Q111 86 95 54M60 77L95 55'),
        ink('M53 96C78 133 49 203 13 192C39 222 124 173 53 96Z'),
        ink('M76 104Q95 75 78 65L95 54Q108 79 76 104Z'))
    add('9', pen('M103 100C117 24 63 49 33 101M31 196Q59 179 93 119'),
        ink('M54 74C24 110 12 210 62 166Q32 205 17 197C1 189 7 111 54 74Z'),
        ink('M117 73Q61 208 47 249L21 250C62 200 91 120 115 72Z'))
    add('0', pen('M102 79C109 39 53 49 31 103M38 198'
                 'C66 206 103 104 102 79M96 98Q117 108 120 77'),
        ink('M57 70C21 105 11 207 55 191C-1 235 -10 120 57 70Z'),
        ink('M100 61Q90 71 92 85Q105 123 103 71Z'))
    return forms


def marks():
    forms = {}

    def add(c, width, *items):
        forms[c] = width, together(*items)

    point = dot(21, 189, 8.6, 11).transform(1, 0, -.32, 1, 60, 0)
    add('.', 51, point)
    add(',', 55,
        ink('M-1 230C18 213 22 199 18 189C15 174 35 170 35 186'
            'C35 198 24 219 0 232Z'))
    add(':', 70, point, move(point, 29, -77))
    add('!', 80, point, ink('M26 173L77 39H92Z'))
    add('—', 286, ink('M12 155H274L271 162H9Z'))
    add('&', 171,
        pen('M14 208C34 249 101 209 88 147C71 73 117 57 154 51'
            'M44 172C41 106 149 126 149 55M76 198Q101 198 144 149'),
        ink('M125 111Q153 88 130 58L158 40Q163 92 125 111Z'),
        ink('M83 123C26 147 53 208 95 191C33 224 10 144 83 123Z'),
        ink('M125 171Q144 129 170 150L156 161Q146 147 125 171Z'))
    add('$', 152,
        pen('M15 237L116 7M34 224L131 11M37 192C4 182 4 145 38 147'
            'M63 53C41 78 96 94 97 128M97 79Q69 55 107 31'),
        ink('M60 53C46 91 121 77 117 143C113 183 70 206 29 191'
            'C112 204 115 126 73 98C50 83 45 68 60 53Z'),
        ink('M45 135Q14 143 15 163Q19 151 46 159Z'),
        ink('M89 73C122 92 142 73 130 44C169 69 130 104 89 73Z'))
    add('£', 180,
        pen('M80 105C77 149 60 202 16 196Q10 195 17 188M83 100'
            'C81 24 174 19 163 68'),
        ink('M52 100Q75 105 102 94L99 112Q79 120 47 116Z'),
        ink('M122 77C124 101 164 84 161 58C183 91 118 136 122 77Z'),
        ink('M13 194C38 129 117 225 158 148C123 247 51 151 13 194Z'))
    return forms


def others():
    import json
    from pathlib import Path
    pieces = json.loads(Path(__file__).with_name('swashes.json').read_text(encoding='utf-8'))
    return {key: (piece['width'], ink(piece['path'])) for key, piece in pieces.items()}


def forms():
    table = lower_case() | lower_two() | caps() | caps_two() | caps_three()
    table.update(figures() | marks() | others())
    # Retain clearance for f and d before a capital, also without kerning.
    for c, extra in [('W', 13), ('U', 6), ('V', 9)]:
        w, p = table[c]
        table[c] = w + extra, move(p, extra)
    for c, extra in [('N', 5), ('&', 9), ('period.knot', 16)]:
        w, p = table[c]
        table[c] = w + extra, p
    return table


def drawings():
    encoded = {' ': dict(advance_width=480, path='')}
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
