"""Long Primer No. 1 and Pica No. 3 from Lindsay, plate 203.

Each grid is three times the width and height of the individual crop
after its clockwise turn. The paths describe visible edges and the centres
of hairlines. Paired curls use the clearer side of the impression.
"""
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from math import hypot
import pathops


def ring(draw, x, y, r, weight=None):
    return draw(f'M{x-r} {y} a{r} {r} 0 1 0 {2*r} 0 a{r} {r} 0 1 0 {-2*r} 0 Z', weight)


def branch(draw):
    return [
        draw('M62 68 L142 68 L142 54 Q221 87 306 59 Q331 70 345 68 L401 68', 6),
        draw('M62 83 Q120 77 179 86 Q253 103 306 71 C342 99 356 100 401 100', 6),
        draw('M62 99 C102 95 137 99 172 104 C135 103 102 101 62 103 Z'),
        draw('M252 91 Q313 98 364 100 M306 59 Q342 92 401 84', 4),
        draw('M62 123 L99 123 L98 137 L177 137 L179 123 L222 123 '
             'C218 178 264 169 282 123 H344 C356 125 354 138 368 137 '
             'C378 136 379 123 389 123 H401', 6),
        draw('M222 123 L229 123 C228 155 243 164 269 122 '
             'C249 173 222 168 222 123 Z'),
        draw('M63 62 L117 68 L63 72 Z M62 78 L92 81 L62 89 Z '
             'M134 68 L142 50 L162 61 Z M62 118 L106 121 L100 128 L62 128 Z '
             'M264 92 L306 68 L281 90 L302 95 Z'),
    ]


def junction(draw):
    return [
        draw('M35 180 L81 176 M145 177 Q195 191 205 170 C211 150 239 152 246 170 '
             'C282 171 296 242 243 238 L214 232 Q202 228 196 243 '
             'L184 232 Q154 218 138 236 M87 231 L34 234', 7),
        draw('M36 193 Q61 186 95 192 M132 191 Q157 184 184 195 Q212 182 224 196 '
             'Q245 201 269 184 M36 209 Q77 197 96 207 '
             'M124 206 Q150 202 165 208 L206 205 Q238 223 269 197', 5),
        draw('M210 176 C208 201 254 184 245 168 C240 149 208 158 210 176 Z', 6),
        draw('M266 183 C277 228 260 233 226 235 C288 261 294 191 266 183 Z'),
        draw('M78 48 C72 70 92 98 66 103 Q87 109 83 129 C73 152 84 159 79 176 '
             'M96 32 C142 26 131 67 121 91 Q120 111 137 113 '
             'C157 118 157 141 137 149 Q118 156 120 179', 7),
        draw('M101 36 Q103 95 100 166 M113 38 Q124 73 117 122 '
             'Q147 126 143 138 Q117 142 112 171', 5),
        draw('M79 234 Q86 255 83 280 M106 242 L107 280 M119 239 L120 280 '
             'M137 238 L134 280', 7),
        draw('M33 225 Q61 240 85 225 L90 251 Q68 232 33 239 Z '
             'M91 31 Q125 25 128 49 Q112 37 104 52 Z '
             'M142 222 Q127 264 137 281 L130 281 L128 238 Z'),
        draw('M76 179 Q79 158 113 185 L98 207 Z M111 227 L126 209 '
             'Q148 230 133 250 Z', 6),
        draw('M79 237 C103 218 103 194 128 176 Q137 172 150 180 '
             'C123 206 114 251 79 237 Z', 6),
    ]


def floret(draw):
    return [
        draw('M70 82 C48 124 109 112 90 84 M92 100 L111 128 '
             'M58 137 Q87 140 112 161 M174 134 L201 106 '
             'M178 195 L200 217 M146 194 Q167 213 169 249', 4),
        ring(draw, 211, 96, 15, 5), ring(draw, 208, 232, 15, 5),
        ring(draw, 88, 218, 29, 5),
        draw('M60 211 C64 158 134 168 126 220 Q114 246 97 246 '
             'C131 227 105 169 60 211 Z'),
        draw('M123 181 Q100 144 119 111 Q142 52 170 119 L173 139 '
             'Q202 132 224 154 Q229 176 190 192 Q160 207 123 181 Z', 5),
        draw('M106 147 L126 162 L132 111 L138 161 L150 119 L145 152 '
             'L162 113 L158 143 L171 130 L171 140 L199 145 L163 157 '
             'L195 155 L145 177 L185 176 L150 185 L170 195 L126 188 Z'),
        draw('M120 134 L124 144 M124 114 L128 122 M132 99 L139 108 '
             'M139 92 L145 99 M148 94 L153 105 M157 108 L150 121 '
             'M188 163 L209 151 M177 174 L209 160 M187 176 L213 166 '
             'M165 188 L192 183 M197 179 L204 175', 3),
    ]


def curl(draw):
    right = draw('M350 173 C324 114 404 100 410 158 C413 205 365 225 306 195 '
                 'Q269 175 266 159 Q298 188 340 198 C417 222 419 119 369 148 '
                 'Q356 155 350 173 Z')
    return [right, draw('M351 173 C360 148 399 146 401 185', 4)]


def scallops(draw):
    half = [draw('M241 84 C289 116 334 72 385 76 '
                 'C422 77 419 108 387 110 C414 100 415 80 384 81 '
                 'C341 81 302 122 241 91 Z'),
            draw('M241 98 L241 84 M253 113 C319 114 303 158 338 195', 4),
            draw('M240 204 Q261 180 271 154 L284 172 L244 209 Z'),
            *curl(draw)]
    result = half + [p.transform(-1, 0, 0, 1, 482, 0) for p in half]
    result += [ring(draw, 241, 113, 12, 5),
               draw('M73 207 H408 M73 240 H408', 4)]
    for j in range(8):
        x = 89 + 43*j
        result.append(draw(f'M{x-15} 239 q-4 -28 15 -28 q19 1 15 28 Z'))
    return result


def square(draw):
    result = [draw('M41 58 V218 H206 M76 58 V181 H206', 5),
              draw('M77 100 C102 28 250 53 183 172 Q196 90 107 82 '
                   'Q87 84 77 100 Z'),
              draw('M91 92 Q176 72 174 159', 4),
              ring(draw, 105, 115, 26, 4), ring(draw, 139, 151, 26, 4)]
    for i in range(4):
        result.append(ring(draw, 59+41*i, 201, 14))
    for i in range(3):
        result.append(ring(draw, 59, 75+42*i, 14))
    return result


def arch(draw):
    parts = [
        draw('M131 278 C59 279 37 109 117 74 C193 33 256 129 323 88 '
             'C413 18 428 115 362 91 M315 92 C322 55 259 53 277 86 '
             'M137 65 Q179 54 218 117 M69 154 C69 79 181 85 161 157 '
             'Q154 168 143 164', 6),
        ring(draw, 125, 163, 19, 5), ring(draw, 222, 128, 12, 6),
        draw('M209 134 C100 177 265 337 127 263 M234 124 '
             'C306 76 336 224 400 174', 5),
        draw('M137 278 C63 253 108 164 148 217 Q158 226 156 245 '
             'C114 201 104 292 165 271 Q185 254 192 207 '
             'Q189 258 168 276 Q149 288 137 278 Z'),
        draw('M111 264 Q107 195 153 234 M182 243 L184 185 M190 233 L195 180', 4),
        draw('M345 158 C322 98 411 86 407 152 Q403 183 382 189 '
             'C406 153 374 104 345 158 Z'),
        draw('M348 160 Q375 109 395 166 M258 143 L322 174 '
             'M276 143 L319 168 M286 138 L326 166', 4),
        draw('M167 272 C209 225 181 142 229 170 Q252 166 263 144 '
             'Q303 173 372 189 L279 167 L255 217 Q235 197 210 198 '
             'Q209 236 167 272 Z'),
        draw('M135 299 Q260 193 405 191 M157 326 Q273 228 405 225', 4),
    ]
    for t in (.059, .216, .373, .526, .675, .818, .951):
        # The bases lie on the lower quadratic rule.
        x = 157*(1-t)**2 + 546*t*(1-t) + 405*t*t
        y = 326*(1-t)**2 + 456*t*(1-t) + 225*t*t
        dx, dy = 116+16*t, -98+95*t
        c, a = dx/hypot(dx, dy), dy/hypot(dx, dy)
        tooth = draw('M-12 0 V-7 A12 12 0 0 1 12 -7 V0 Z')
        parts.append(tooth.transform(c, a, -a, c, x, y))
    return parts


def drawing(unit, draw, bounds, advance):
    maker = {'long-primer-1-repeat': branch, 'long-primer-1-corner': junction,
             'pica-3-flower': floret, 'pica-3-repeat': scallops,
             'pica-3-arch-left': arch, 'pica-3-arch-small': square}[unit]
    shape = pathops.Path()
    for p in maker(draw):
        shape = pathops.op(shape, p, pathops.PathOp.UNION)
    x, y, right, bottom = shape.bounds
    left, low, high_x, high_y = bounds
    sx, sy = (high_x - left) / (right - x), (high_y - low) / (bottom - y)
    pen = SVGPathPen(None)
    shape.draw(TransformPen(pen, (sx, 0, 0, -sy, left - sx*x, high_y + sy*y)))
    return dict(path=pen.getCommands(), advance_width=advance)
