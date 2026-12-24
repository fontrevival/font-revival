"""Richard Smith's Spencerian Script, Philadelphia, 1878.

The guides here run upward with 100 divisions per small-letter body. In
the lowercase study the slope of the writing is removed before measurement
and applied to the pen paths before outlining. A common point at height
42 connects consecutive letters. See METHOD.md for the separate readings.
"""
import pathops
from fontTools.pens.roundingPen import RoundingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path


SLANT = 0.84
FINE = 4.6
SCALE = 4
METRICS = dict(units_per_em=2000, cap_height=1320, x_height=400, ascent=1460,
               descent=-900, win_ascent=1460, win_descent=900, line_gap=90)


def shape(d, width=0, slant=SLANT):
    path = pathops.Path()
    parse_path(d, path.getPen())
    if slant:
        path = path.transform(1, 0, slant, 1, 0, 0)
    if width:
        path.stroke(width, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4)
        path.convertConicsToQuads(.03)
    return path


def fine(d, width=FINE):
    return shape(d, width)


def ink(d):
    return shape(d)


def offset(p, x, y=0):
    return p.transform(1, 0, 0, 1, x, y)


def combine(*parts):
    result = pathops.Path()
    for p in parts:
        result = pathops.op(result, p, pathops.PathOp.UNION)
    clean = pathops.Path()
    for contour in result.contours:
        # Suppress minute enclosed seams where two strokes meet.
        if contour.area >= 6:
            clean.addPath(contour)
    return clean


def mark(x, y, r, slant=SLANT):
    u = x + y * slant
    k = .552285 * r
    return shape(f'M{u-r} {y}c0 {k} {r-k} {r} {r} {r} '
                 f'c{k} 0 {r} {k-r} {r} {-r} '
                 f'c0 {-k} {k-r} {-r} {-r} {-r} '
                 f'c{-k} 0 {-r} {r-k} {-r} {r}Z', slant=0)


def tee():
    return combine(
        fine('M0 42 C24 90 32 140 42 180'),
        ink('M32 270 H49 L53 73 C54 23 63 3 79 1 L79 -4 '
            'C47 -2 32 30 32 80 Z'),
        fine('M77 -1 C96 -4 106 12 121 42'))


def lower_case():
    result = {}

    def put(letter, width, *parts):
        result[letter] = (width, combine(*parts))

    # The sloping entry runs into the top cut of i. The fine return
    # at the bottom carries the hand to the next letter.
    def start():
        return fine('M0 42 C10 62 21 86 31 100 L42 100')

    def short():
        return ink('M30 100 H52 C50 71 48 30 55 12 Q61 1 69 0 '
                   'L68 -4 C43 -3 33 28 32 59 Z')

    def end():
        return fine('M66 -1 C82 -5 92 14 106 42')

    def little():
        return combine(start(), short(), end())

    def tall():
        return combine(
            fine('M0 42 C16 74 31 106 51 131 C84 172 108 214 108 254 '
                 'C108 289 93 318 73 318 C52 318 35 284 35 231'),
            ink('M73 320 C46 319 28 279 28 225 C28 167 33 110 32 62 '
                'L52 62 C53 113 40 189 40 232 C40 281 50 313 73 316 Z'))

    def down():
        return ink('M32 108 C33 68 31 29 30 0 H53 Q50 51 52 108 Z')

    def oval_top():
        return combine(
            fine('M0 42 C14 70 34 98 93 99 Q108 100 127 98'),
            ink('M70 99 C34 95 20 67 22 47 C24 22 43 -3 62 -3 L62 1 '
                'C49 3 42 19 42 47 C42 76 49 90 72 95 Z'),
            fine('M60 -1 C88 -1 106 50 119 91'))

    def bottom():
        return ink('M51 103 C50 55 48 24 57 10 Q61 2 69 1 L69 -3 '
                   'C48 -3 31 29 32 65 L32 103 Z')

    def loop(long_s=False):
        return combine(
            ink('M31 100 H51 C53 18 54 -79 49 -122 C46 -148 40 -162 23 -162 '
                'L23 -158 C39 -157 36 -124 35 -90 C33 -32 34 43 31 100 Z'),
            fine('M24 -160 C-12 -159 -16 -83 16 -43 ' +
                 ('C53 -5 98 -1 120 42' if long_s else 'C48 -4 67 -2 89 42')))

    put('i', 106, little(), mark(46, 206, 8.6))
    put('j', 89, start(), loop(), mark(46, 206, 8.6))
    put('l', 106, tall(), bottom(), end())
    put('a', 184, oval_top(), offset(combine(short(), end()), 78))
    put('g', 167, oval_top(), offset(loop(), 78))
    put('d', 184, oval_top(), offset(end(), 78),
        offset(ink('M29 270 H46 C46 190 52 111 52 66 Q50 1 69 1 L69 -3 '
            'C41 0 31 34 31 73 Q32 164 29 270 Z'), 78))
    put('q', 175, oval_top(),
        ink('M109 100 H129 C128 -5 136 -105 139 -195 L134 -198 '
            'C107 -176 110 -63 109 100 Z'),
        fine('M136 -196 C144 -133 136 -16 175 42'))
    # At the beginning of the second stroke the broad body of u has
    # not yet reached its joining height.
    def cup():
        return combine(start(), short(),
                       fine('M66 -1 C94 -5 109 70 130 100 H144'))

    put('u', 207, cup(), offset(combine(short(), end()), 101))
    put('y', 190, cup(), offset(loop(), 101))
    put('t', 121, tee(), fine('M2 199 H91'))

    def hump():
        return combine(
            fine('M0 42 C15 72 30 103 48 103 C62 103 79 78 79 43'),
            ink('M46 105 C78 105 90 65 90 37 L94 0 H70 '
                'C69 56 72 95 46 101 Z'))

    def last_hump():
        return combine(
            fine('M0 42 C16 74 29 103 48 103 Q58 103 65 92'),
            ink('M51 105 C73 102 87 78 87 49 C87 22 91 4 109 1 '
                'L109 -4 C78 -3 65 21 65 53 C65 78 66 96 51 101 Z'),
            fine('M107 -1 C124 -4 138 8 155 42'))

    def shoulder():
        return combine(fine('M82 1 Q90 19 101 42'), offset(last_hump(), 101))

    put('n', 256, hump(), shoulder())
    put('m', 357, hump(), fine('M82 1 Q90 19 101 42'), offset(hump(), 101),
        offset(shoulder(), 101))
    put('h', 216, tall(), down(), fine('M47 1 Q53 24 61 42'),
        offset(last_hump(), 61))
    put('p', 216,
        fine('M0 42 C35 112 36 222 38 244 M43 1 Q52 24 61 42'),
        ink('M34 250 H43 Q54 129 54 -157 H29 C34 -52 38 135 34 250 Z'),
        offset(last_hump(), 61))
    # Rounded entries from Coaching Club and Philadelphia.
    def round_open():
        return combine(
            fine('M0 42 C13 68 33 104 52 104'),
            ink('M53 106 C29 106 15 82 15 55 C15 25 33 -4 58 -4 L58 0 '
                'C43 1 35 17 35 53 C35 82 39 101 53 102 Z'),
            fine('M56 -2 C76 -4 90 10 106 42'))

    put('c', 106, round_open(), fine('M51 104 Q70 104 78 83'),
        ink('M67 96 C88 86 92 65 80 65 Q70 66 67 96 Z'))
    put('e', 106, round_open(), fine('M51 104 C81 104 100 46 28 49'))
    put('o', 129,
        fine('M0 42 Q27 102 54 102 C98 102 99 -3 58 -3'),
        ink('M56 104 C32 105 17 81 17 57 C17 23 37 -5 58 -5 '
            'L58 -1 Q35 1 37 58 C38 86 42 100 56 100 Z'),
        fine('M86 58 C100 36 120 24 129 42'))

    def open_side():
        return combine(
            fine('M65 -1 C88 -6 111 20 111 55 Q111 77 99 95'),
            ink('M110 45 C113 58 116 93 93 103 C92 86 102 70 110 45 Z'),
            fine('M111 52 C127 32 146 28 153 42'))

    put('b', 153, tall(), bottom(), open_side())
    put('v', 182, fine('M0 42 Q28 102 47 102'),
        ink('M46 104 C73 103 83 73 83 42 Q83 4 97 1 L97 -3 '
            'C68 -2 61 30 61 55 Q61 97 46 100 Z'), offset(open_side(), 29))
    put('w', 254, cup(), offset(combine(short(), open_side()), 101))

    def final_bend():
        return combine(
            ink('M41 95 C90 65 53 1 84 0 L84 -4 C34 -3 68 56 41 95 Z'),
            fine('M81 -2 C104 -2 115 10 131 42'))

    put('r', 131, fine('M0 42 Q20 82 21 108 M21 108 Q36 102 47 90'),
        ink('M21 105 Q-3 123 11 135 Q30 124 21 105 Z'), final_bend())
    put('s', 128, fine('M0 42 C13 68 30 92 36 114 Q39 123 36 130'),
        ink('M37 125 C22 96 86 72 86 38 C86 10 66 -3 42 -3 L42 1 '
            'C78 0 77 44 50 81 C37 99 30 113 37 126 Z'),
        fine('M45 -1 C27 -1 12 10 13 28 M45 -1 C90 1 115 16 128 42'),
        mark(15, 25, 8))
    put('x', 168,
        fine('M0 42 C17 76 32 100 55 100 Q87 100 87 57 '
             'C87 16 65 -4 38 -2 Q18 0 16 12 M87 58 C88 93 99 102 111 99'),
        ink('M54 102 C94 102 91 69 91 44 C91 14 96 2 117 0 L117 -4 '
            'C63 -4 84 51 77 76 Q73 96 54 98 Z'),
        mark(111, 99, 5.3), mark(17, 11, 5), fine('M116 -2 Q146 -2 168 42'))
    put('k', 208, tall(), down(),
        fine('M43 3 C60 66 79 121 116 121 C138 121 149 101 149 92'),
        ink('M144 106 C161 89 145 62 113 71 L111 75 Q142 75 144 106 Z'),
        fine('M114 73 Q90 86 78 83 Q94 79 103 69'),
        ink('M93 80 C140 69 112 7 152 1 L152 -3 C110 -4 119 28 111 52 Q109 67 93 80 Z'),
        fine('M150 -1 Q187 -1 208 42'))
    put('f', 126, tall(),
        ink('M32 91 L52 91 Q55 34 53 -90 C52 -162 62 -194 83 -197 '
            'L83 -201 C47 -195 31 -148 32 -72 Z'),
        fine('M81 -199 C125 -206 134 -29 5 89 Q75 21 126 42'))
    put('ſ', 120, tall(), loop(long_s=True))
    # The z on the patent has a shaded turn at the foot of the body
    # and a second, lower loop to the right of the first downstroke.
    put('z', 183,
        fine('M0 42 C14 70 31 103 57 103'),
        ink('M54 105 C96 106 104 62 101 14 L85 9 C80 47 89 98 54 101 Z'),
        fine('M88 9 Q117 13 136 -14'),
        ink('M104 11 C181 -8 178 -150 144 -191 L136 -192 '
            'C151 -153 152 -22 104 11 Z'),
        fine('M142 -187 C115 -229 82 -93 183 42'))
    return result


# The widely sweeping capitals and the figures are measured at the
# angle of the writing, without removing the slope.
def hair(d, width=FINE):
    return shape(d, width, 0)


def shade(d):
    return shape(d, 0, 0)


def capitals():
    result = {}

    def put(letter, width, *parts):
        result[letter] = (width, combine(*parts))

    put('A', 430,
        hair('M500 131 C498 260 334 286 167 241 C-39 186 -45 4 112 4'),
        shade('M105 6 C259 1 325 127 480 231 Q554 286 618 325 L617 319 '
              'C471 228 390 90 265 34 Q195 -2 105 1 Z'),
        shade('M611 318 L620 325 Q475 154 365 0 H342 Q475 170 611 318 Z'),
        hair('M431 43 C352 -6 319 58 389 90'),
        shade('M358 68 Q383 102 396 94 C408 80 379 75 358 68 Z'))
    put('B', 330,
        hair('M175 164 C75 197 -49 82 30 62 C88 44 155 109 196 151 '
             'M221 120 C143 274 354 389 384 277'),
        shade('M385 284 C432 182 311 168 256 158 L254 163 '
              'C333 179 397 219 380 283 Z'),
        shade('M308 161 C369 104 281 -8 200 -9 L200 -4 '
              'C258 1 332 95 291 164 Z'),
        hair('M294 165 C327 154 303 118 318 106 '
             'M203 -6 C114 4 230 130 349 99'),
        shade('M77 -4 L103 -4 C160 64 220 175 319 240 L316 243 '
              'C235 191 124 58 77 -4 Z'))
    put('C', 309,
        hair('M381 156 C357 259 187 278 66 225 C-19 188 -32 83 80 80 '
             'C216 77 379 221 350 256'),
        shade('M353 257 C329 298 220 195 226 128 L231 129 '
              'C241 186 326 284 349 253 Z'),
        hair('M229 132 C239 23 451 222 403 307 Q387 336 325 315'),
        shade('M341 321 C230 291 90 80 168 7 L163 18 '
              'C119 87 263 297 345 317 Z'),
        hair('M157 25 C180 -36 257 -20 306 12 Q327 26 344.28 42'))
    put('C.alt', 314,
        hair('M384 168 C291 280 103 286 23 204 C-25 156 13 97 116 113 '
             'C256 135 454 354 355 321 Q331 319 301 302'),
        shade('M307 307 C222 258 49 99 151 6 L155 10 '
              'C85 110 241 254 307 301 Z'),
        hair('M144 16 C205 -42 302 24 324 113 C350 214 182 148 186 41'))
    put('D', 329,
        hair('M325 194 C363 -25 186 -146 87 -58 Q56 -29 53 23'),
        shade('M55 1 C49 100 155 286 293 319 L292 324 '
              'C162 299 23 146 55 1 Z'),
        hair('M278 318 C433 353 443 177 303 49 C160 -87 160 60 18 21 '
             'C-30 7 22 -23 133 10'),
        shade('M107 5 C197 32 237 167 317 231 Q363 268 415 285 L414 280 '
              'C281 247 303 80 128 6 L106 0 Z'))
    put('E', 183,
        hair('M64 87 C118 225 250 156 181 51 C118 -39 7 -13 5 51'),
        shade('M9 43 C19 114 61 169 130 195 L127 199 '
              'C44 177 -8 125 3 43 Z'),
        hair('M105 186 C158 220 198 165 152 184 M141 188 '
             'C99 235 212 354 250 319 C286 285 148 182 62 217 '
             'C-9 244 157 335 234 260 Q246 222 214 192'),
        shade('M138 191 C100 240 182 318 222 325 L224 321 '
              'C171 293 121 219 145 190 Z'))
    put('F', 334,
        hair('M163 77 C57 185 286 406 357 337 C416 279 242 88 204 144 '
             'C164 203 330 395 467 283 Q500 256 529 284 '
             'M357 60 C288 214 5 184 4 65 Q4 -1 102 1'),
        shade('M74 4 C234 -10 299 188 429 281 L430 276 '
              'C326 186 297 -14 74 -1 Z'),
        shade('M307 76 Q328 123 363 141 L364 137 Q337 118 320 71 Z'))
    put('G', 373,
        hair('M2 0 C130 34 331 120 451 265 C533 365 438 322 399 293'),
        shade('M416 305 C350 274 270 181 279 123 L284 122 '
              'Q297 200 419 302 Z'),
        hair('M281 131 C276 56 410 142 458 193 '
             'M313 1 C428 37 428 180 291 193 C130 205 49 23 169 -5'),
        shade('M143 6 C261 -35 355 126 457 195 L460 191 '
              'C380 139 284 -61 143 1 Z'))
    put('H', 489,
        hair('M3 -2 C236 -2 434 269 554 322 M325 1 '
             'C459 75 286 267 119 138 C40 77 69 -4 153 -4'),
        shade('M150 -2 C326 -5 410 198 552 323 L556 321 '
              'C416 186 389 -3 150 -6 Z'),
        hair('M418 39 C496 269 384 133 463 99 Q503 77 557 127'),
        shade('M389 -3 L408 -3 C471 137 546 228 600 240 L598 244 '
              'C518 225 426 88 389 -3 Z'),
        hair('M589 239 C606 247 630 245 615 225 Q615 253 658 267'),
        mark(616, 222, 7, 0))
    put('I', 318,
        hair('M327 22 C272 172 -1 209 2 72 Q8 -3 127 -3 '
             'M339 45 C247 137 377 347 427 321 Q443 313 423 273'),
        shade('M99 2 C273 -12 372 176 430 295 L435 296 '
              'C371 126 274 -23 99 -4 Z'))
    put('J', 364,
        hair('M352 26 C221 176 368 355 392 318 Q403 306 396 278 '
             'M36 -164 C-51 -137 77 -7 242 39 Q312 58 385 75'),
        shade('M34 -162 C132 -183 364 105 394 281 L399 281 '
              'C393 128 186 -209 34 -166 Z'))
    put('K', 430,
        hair('M0 1 C111 11 271 101 440 302 '
             'M310 117 C215 212 80 109 92 36 Q97 -6 161 -6'),
        shade('M138 -2 C295 -12 377 234 441 305 L444 302 '
              'C371 197 335 -13 138 -8 Z'),
        hair('M435 -93 C305 -81 375 101 402 167'),
        shade('M399 164 C505 169 539 328 638 325 L639 321 '
              'C566 312 539 164 399 160 Z'))

    put('L', 324,
        hair('M431 163 C357 277 98 332 60 201 C30 104 146 86 248 102 '
             'M260 110 C368 164 499 302 452 320 Q430 331 389 302'),
        shade('M399 312 C259 197 264 -10 66 -1 L67 -6 '
              'C290 -14 271 188 405 311 Z'),
        hair('M106 -3 C-32 -5 -24 58 112 24 Q186 5 216 -2 Q311 -21 359.28 42'))
    # The M and N share the oval entry and the sloping first stroke.
    def entry():
        return combine(
            hair('M50 -48 C-112 97 184 407 265 302 C321 232 163 68 119 117 '
                 'C85 158 259 326 311 233'),
            shade('M303 243 C345 180 188 83 118 -7 H149 '
                  'C213 74 354 180 308 244 Z'))

    put('M', 393, entry(),
        hair('M142 0 C228 83 357 232 385 198 C404 174 309 65 247 -9 '
             'C335 78 444 195 469 174 Q479 165 454 130'),
        shade('M469 177 C474 129 232 -90 382 -164 L384 -160 '
              'C263 -89 504 148 469 177 Z'))
    put('N', 311, entry(),
        hair('M145 0 C226 87 353 214 373 174 Q375 159 351 121 '
             'M50 -48 Q126 -85 205 -12'),
        shade('M369 181 C372 126 180 -64 282 -162 L285 -159 '
              'C207 -55 408 144 369 181 Z'))
    put('O', 262,
        hair('M388 242 C357 320 287 340 210 310 M3 49 C0 -129 317 40 324 230 '
             'Q326 274 280 275 M67 -24 C95 -123 303 -49 238 199'),
        shade('M212 307 C109 269 -1 146 5 47 L0 46 '
              'C-7 161 118 273 211 312 Z'),
        shade('M65 -26 C24 77 162 259 280 277 L280 273 '
              'C165 247 44 55 70 -27 Z'))
    def crown():
        return combine(
            hair('M69 50 C-107 105 109 376 206 316 Q229 303 229 279'),
            shade('M227 280 C230 224 127 97 73 123 L72 118 '
                  'C139 94 248 220 231 280 Z'),
            hair('M73 121 C-6 142 185 342 264 271 Q307 231 274 177'))

    put('P', 187, crown(),
        hair('M275 179 C242 94 129 76 194 138 Q258 193 293 187'),
        shade('M70 -13 L93 -13 C173 36 151 140 269 186 L265 189 '
              'C164 151 148 38 70 -13 Z'))
    put('Q', 326, crown(),
        hair('M275 179 C230 74 77 -16 13 22 Q-7 33 5 49 M248 -19 '
             'C322 -12 340 42 311 67 Q284 99 243 82'),
        shade('M3 50 C78 96 156 -12 250 -17 L250 -21 '
              'C165 -31 71 88 6 47 Z'))
    put('R', 348,
        hair('M249 28 C31 94 241 379 377 312 Q434 284 433 237 '
             'M325 24 C299 212 8 219 3 123 C-3 54 121 30 255 143'),
        shade('M430 249 C420 172 326 80 263 114 L255 113 '
              'C321 60 451 170 435 248 Z'),
        shade('M128 -9 L152 -9 Q250 150 327 231 L324 235 Q249 166 128 -9 Z'),
        hair('M258 111 C225 145 280 167 282 110 M319 -66 Q352 -74 369 -48'),
        shade('M281 119 C289 64 241 -46 321 -68 L321 -64 '
              'C268 -50 300 32 282 124 Z'))
    put('S', 349,
        hair('M0 43 C201 59 480 200 520 300 C543 358 443 306 409 245 '
             'M370 75 C295 225 71 159 108 44 Q116 17 143 3'),
        shade('M142 5 C256 -24 324 78 349 138 Q368 192 407 246 L411 245 '
              'C339 145 367 22 239 -5 Q189 -17 141 1 Z'))
    put('T', 311,
        hair('M149 71 C48 171 269 396 332 307 C381 236 221 90 189 127 '
             'C141 180 310 368 423 260 Q459 227 485 257 '
             'M326 67 C274 196 8 178 3 58 Q1 8 55 -3'),
        shade('M53 -1 C205 -16 311 184 390 252 L394 249 '
              'C305 172 297 -15 53 -5 Z'))
    put('U', 313,
        hair('M292 -99 C44 -189 -131 118 145 284 C244 344 310 331 317 290 '
             'M145 0 C141 -60 372 119 433 214 Q466 263 405 213'),
        shade('M314 293 C298 224 113 74 142 0 L147 1 '
              'C123 28 345 210 319 293 Z'),
        shade('M417 224 C321 143 193 -50 244 -129 L247 -127 '
              'C228 -53 330 134 420 221 Z'))
    put('V', 230,
        hair('M62 9 C-88 111 83 359 193 310 Q217 298 218 265 '
             'M71 -3 C52 -117 195 23 262 139 C325 248 343 156 314 155 '
             'C288 157 326 183 349 201 Q419 254 374 298 '
             'M62 9 C125 -20 183 -3 265.28 42'),
        shade('M216 273 C215 204 79 89 69 -6 L73 -2 '
              'C83 57 249 190 220 275 Z'),
        shade('M207 328 C283 255 324 371 375 300 L372 297 '
              'C328 346 283 240 204 326 Z'))
    put('W', 303,
        hair('M151 -90 C-117 -70 14 312 206 323 Q243 329 247 307 '
             'M94 -6 C175 53 368 334 369 294 Q370 266 318 235 '
             'M257 -7 Q355 270 421 252'),
        shade('M90 -8 C154 83 248 234 244 309 L249 308 '
              'C279 241 207 122 96 -10 Z'),
        shade('M254 -9 Q282 231 361 298 L363 295 Q301 217 260 -9 Z'),
        mark(422, 248, 7, 0))
    put('X', 356,
        hair('M19 93 C-65 198 182 382 217 309 C247 249 103 70 55 140 '
             'C22 189 199 363 241 261 Q255 242 247 214 '
             'M187 104 C151 -65 335 1 350 125 C362 244 212 154 212 42'),
        shade('M35 31 C90 -20 190 110 243 205 Q301 298 352 278 L351 274 '
              'C274 279 237 83 111 23 Q58 0 35 27 Z'),
        mark(39, 31, 8, 0))
    put('Y', 255,
        hair('M42 -24 C-59 83 110 318 211 322 Q244 321 240 291 '
             'M73 20 C84 -38 326 231 310 230 C281 249 201 121 174 76 '
             'M11 -170 C-38 -152 99 -65 166 -12 L290.28 42'),
        shade('M237 297 C218 236 47 72 72 16 L76 18 '
              'C69 69 262 217 242 299 Z'),
        shade('M171 76 Q66 -161 10 -168 L12 -172 Q84 -172 176 74 Z'))
    put('Z', 381,
        hair('M66 52 C173 129 321 238 348 302 M308 220 Q348 200 405 247 '
             'M217 82 C184 120 301 119 303 57 '
             'M9 -194 C-61 -162 193 -32 416.28 42'),
        shade('M309 219 C291 261 348 348 357 316 C365 288 335 253 309 219 Z'),
        shade('M216 85 C274 73 310 182 405 249 L407 245 Q283 64 216 80 Z'),
        shade('M300 59 C290 -63 80 -253 9 -192 L5 -196 '
              'C87 -284 336 -85 305 60 Z'))
    return result


def figures():
    # The two rows on the 1892 leaves 42 and 43 agree on the position
    # of the rising six and descending four, seven and nine.
    result = {}

    def put(char, origin, *parts):
        result[char] = (224, offset(combine(*parts), -origin))

    put('1', -23,
        hair('M9 67 L156 191'),
        shade('M12 8 H34 Q94 115 153 186 L149 185 Q86 122 12 8 Z'))
    put('2', 172,
        hair('M323 176 C307 96 205 75 260 152 C288 193 343 207 347 164 '
             'M199 5 C221 33 264 48 308 80 M312 21 Q330 29 342 43'),
        shade('M343 178 C351 123 304 77 231 30 L236 27 '
              'C315 65 375 120 347 179 Z'),
        shade('M197 5 Q222 40 254 29 C282 19 291 5 319 27 L318 22 '
              'C285 -12 249 33 228 23 Q210 19 200 3 Z'))
    put('3', 383,
        hair('M461 170 C451 107 498 155 511 174 '
             'M462 171 C475 199 530 188 524 167 '
             'M489 106 Q496 108 505 104 M461 86 C414 44 424 1 463 5'),
        shade('M521 169 Q507 124 485 110 L485 105 '
              'C513 116 535 146 525 170 Z'),
        shade('M503 106 C582 90 519 3 462 3 L462 7 '
              'C498 8 553 88 500 102 Z'))
    put('4', 597,
        hair('M668 37 C645 4 612 7 624 26 C637 52 713 -7 797 37 '
             'M803 115 L821 138'),
        shade('M764 193 H785 Q742 106 664 32 L662 36 Q727 106 764 193 Z'),
        shade('M694 -47 H711 Q761 60 806 116 L804 118 Q742 47 694 -47 Z'))
    put('5', 887,
        hair('M1013 171 L988 119 C968 91 934 110 971 125 '
             'Q1002 138 1017 108 M928 78 Q899 41 917 13'),
        shade('M1014 175 C1056 159 1061 197 1091 179 '
              'C1063 186 1055 147 1013 171 Z'),
        shade('M1010 113 C1017 49 949 -26 918 15 L915 12 '
              'C958 -36 1054 63 1014 116 Z'))
    put('6', 11,
        hair('M59 16 C82 117 166 187 167 131 Q167 83 115 29 Q55 -28 36 23'),
        shade('M34 21 L38 22 Q78 206 225 301 L223 306 Q40 181 31 53 Z'))
    put('7', 229,
        hair('M285 105 L334 183 M293 119 Q365 205 378 176 '
             'M373 140 Q390 121 448 185 M356 60 L451 189'),
        shade('M370 182 C374 166 342 126 387 135 L387 139 '
              'C368 130 406 190 366 185 Z'),
        shade('M235 -100 H256 Q324 19 443 176 L439 177 Q319 36 235 -100 Z'))
    put('8', 443,
        hair('M645 273 C658 196 610 129 555 114 C454 88 473 -29 541 -1 '
             'M576 181 C606 244 707 162 613 86'),
        shade('M575 183 C525 137 630 19 540 1 L541 -3 '
              'C653 18 552 136 579 181 Z'))
    put('9', 663,
        hair('M850 179 C895 197 892 145 867 112 '
             'C816 44 724 -16 738 55'),
        shade('M851 182 C803 171 734 106 735 52 L739 49 '
              'C751 84 814 161 854 178 Z'),
        shade('M685 -108 H706 Q780 -3 869 114 L865 115 Q761 -7 685 -108 Z'))
    put('0', 921,
        hair('M965 30 C963 -77 1138 142 1112 175 Q1102 194 1072 176'),
        shade('M964 18 C979 70 1027 150 1083 179 L1081 183 '
              'C1017 157 950 61 964 18 Z'))
    return result


def marks():
    result = {}

    def put(char, advance, *parts):
        result[char] = (advance, combine(*parts))

    put('$', 314,
        hair('M15 -101 L296 291 M33 -101 L315 291'),
        hair('M100 82 C49 53 89 -37 166 3 M245 147 C310 167 262 266 198 207'),
        shade('M119 88 C124 76 92 60 94 78 C96 94 117 96 119 88 Z '
              'M264 162 C268 149 240 132 239 148 C237 163 257 169 264 162 Z'),
        shade('M201 211 C134 149 269 55 165 0 L163 4 '
              'C246 63 119 147 198 213 Z'))
    put('£', 338,
        hair('M116 110 H247 M105 85 H236 M119 11 '
             'C72 -24 -9 -10 19 10 M250 196 C286 239 333 244 340 211 '
             'C354 156 265 89 268 134 Q270 177 317 195 '
             'M184 -9 Q243 -11 251 33'),
        shade('M114 9 C166 45 173 151 253 202 L257 200 '
              'C211 148 207 61 118 7 Z'),
        shade('M16 10 C43 43 131 -7 192 -7 L190 -11 '
              'C122 -11 44 29 19 6 Z'))
    put('&', 214,
        hair('M43 80 C21 131 56 220 101 246 Q136 265 132 226 '
             'C128 196 107 166 93 144 M8 12 C22 -15 66 46 97 96 '
             'Q144 166 197 190 M42 83 C66 29 126 21 158 77'),
        shade('M102 249 C62 235 17 133 38 85 L42 85 '
              'C27 138 75 235 103 245 Z'),
        shade('M99 155 C77 117 -22 34 7 10 L11 13 '
              'C-5 36 85 114 103 154 Z'))
    put('.', 82, mark(42, 6, 8.7, 0))
    put(',', 85,
        hair('M-17 -57 Q13 -34 34 -9'),
        shade('M12 -31 Q25 -18 33 -5 C45 14 54 8 51 1 Q45 -14 14 -34 Z'))
    put('’', 83,
        hair('M108 145 Q143 161 149 185'),
        shade('M137 161 C137 173 145 202 155 193 Q164 184 139 159 Z'))
    put('-', 200, hair('M70 42 H175 M74 63 H179', 6))
    return result



def others():
    result = {}
    h = lower_case()['h'][1]
    result['t_h'] = (337, combine(
        tee(), offset(h, 121),
        fine('M-11 132 C-9 257 220 112 284 214 Q301 233 287 264')))
    foot = ink('M35 269 L45 270 Q50 201 54 0 H32 Q37 195 35 269 Z')
    entry = fine('M0 42 C19 80 29 181 42 269')
    result['t.fina'] = (193, combine(offset(foot, 59),
        fine('M0 42 C27 96 96 197 100 268 '
             'M97 35 C67 77 72 127 37 127 C-16 127 5 30 112 29 '
             'Q157 24 190 141')))
    result['t.swash'] = (275, combine(foot, entry,
        fine('M-16 81 Q14 34 67 47 M158 54 C256 32 303 -101 76 -17'),
        ink('M63 48 C100 61 100 78 164 55 L161 51 Q121 66 68 44 Z')))
    # Terminal sweep continuing the join in Drive.
    result['period.swash'] = (351, combine(
        mark(60, 12, 8.7, 0),
        hair('M35.28 42 C183 176 416 65 329 -23 '
             'Q307 -41 259 -34 M30 -34 Q66 -1 117 3'),
        shade('M95 2 C170 24 247 -49 302 -32 L300 -36 '
              'C228 -58 177 10 96 -2 Z')))
    return result


def drawings():
    encoded = {' ': dict(advance_width=844, path='')}
    extra = {}
    for key, (width, path) in (lower_case() | capitals() | figures() | marks() | others()).items():
        pen = SVGPathPen(None)
        grid = RoundingPen(pen, roundFunc=lambda v: round(v * 64) / 64)
        path.draw(TransformPen(grid, (SCALE, 0, 0, SCALE, 0, 0)))
        table = encoded if len(key) == 1 else extra
        table[key] = dict(advance_width=width * SCALE, path=pen.getCommands(),
                          preserve_coordinates=True, preserve_commands=True)
    return encoded, extra


def master(family, output):
    import trace_specimen as tracing
    regular, extra = drawings()
    features = (family / 'source' / 'features.fea').read_text(encoding='utf-8')
    tracing.assemble(family, regular, {"'": '’'}, output, features, METRICS, extra)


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
