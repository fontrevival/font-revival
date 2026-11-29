"""Registered outline of the Lindsay lower-right blind-stamped ivy corner."""
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path
import pathops

NATIVE_BOX = [2912,2260,3690,2920]
# The ordinates are measured in the front cover crop, y increasing downwards.
# Leaves follow the edge of the pressed cloth. Veins use the observed incisions.
LEAVES = [
    "M753 63 C729 79 704 102 687 136 C666 126 642 137 624 153 "
    "C614 162 609 174 592 179 C609 188 625 212 646 220 C656 222 664 218 677 210 "
    "C682 230 689 244 713 250 C725 253 739 249 754 251 C750 234 753 223 750 199 "
    "C747 179 738 171 725 160 C746 146 749 124 752 110 C749 91 757 78 753 63 Z",
    "M742 406 C722 420 686 425 662 440 C640 457 649 477 674 499 "
    "C632 486 607 513 588 545 C573 569 569 584 536 598 C569 601 605 590 625 593 "
    "C644 596 657 602 677 601 C704 603 722 597 749 605 C754 581 743 550 733 529 "
    "C726 514 718 509 708 504 C738 498 750 477 749 451 C746 433 751 417 742 406 Z",
    "M245 438 C242 461 214 469 199 485 C181 502 186 523 180 538 "
    "C151 533 128 538 111 554 C94 568 89 585 57 600 C82 598 105 613 132 616 "
    "C158 624 174 615 193 608 C212 622 246 630 300 630 C292 614 290 590 273 571 "
    "C259 555 245 551 233 549 C250 520 255 492 254 474 C252 460 249 450 245 438 Z",
]
STEMS = [
    (19,"M230 554 C281 551 303 514 342 482 C385 445 458 456 506 424 "
        "C561 388 602 345 633 296 C651 270 672 250 683 210"),
    (11,"M474 452 C534 448 608 466 665 509"),
    (12,"M412 458 C386 459 339 465 322 441 C297 404 330 369 358 373 "
        "C378 376 389 398 375 418 C364 435 338 431 333 413 C330 404 337 395 347 395"),
    (9,"M357 377 C386 398 414 405 432 388 C449 373 438 350 425 348"),
    (11,"M589 359 C592 334 602 297 590 273 C580 252 551 251 537 266 "
        "C526 282 531 303 549 307 C563 311 574 302 575 289 C576 282 570 276 563 274"),
    (8,"M540 302 C521 322 499 342 475 330 C457 322 451 308 460 296 "
        "C467 287 482 288 487 298 C490 304 488 308 482 312"),
    (12,"M605 340 C639 304 679 289 709 315 C734 340 726 372 697 382 "
        "C678 391 655 377 652 358 C650 345 659 336 670 337 C680 337 690 343 689 352"),
    (8,"M579 392 C609 380 640 367 657 375"),
    (10,"M593 464 C613 456 628 443 637 434"),
    (10,"M509 458 C533 467 565 480 568 517 C570 549 543 567 518 559 "
        "C496 552 488 528 501 513 C512 501 529 500 538 514 C542 522 537 532 528 533"),
    (10,"M407 472 C376 474 345 499 327 526 C313 544 322 562 345 565 "
        "C368 568 386 555 384 533 C383 520 375 514 365 517 C352 522 349 534 356 541"),
    (7,"M371 563 C390 566 411 555 418 538 C422 524 414 514 404 514 "
       "C395 513 389 522 391 531 C393 537 398 540 402 540"),
    (7,"M417 544 C435 546 451 560 458 579"),
]
VEINS = [
    (4,"M683 211 C697 159 724 107 750 68"),
    (4,"M691 180 C659 161 643 170 598 181"),
    (4,"M691 181 C721 180 741 205 750 241"),
    (4,"M665 507 C701 481 722 435 742 412"),
    (4,"M665 508 C624 529 603 581 558 593"),
    (4,"M665 509 C691 554 707 575 738 598"),
    (4,"M233 549 C197 560 148 576 96 594"),
    (4,"M217 553 C198 534 196 516 211 493"),
    (4,"M233 550 C246 586 260 602 290 622"),
]


def paths_for(data, stroked):
    paths=[]
    for row in data:
        width, command = row if stroked else (None,row)
        p=pathops.Path()
        parse_path(command,p.getPen())
        if width is not None:
            p.stroke(width,pathops.LineCap.ROUND_CAP,pathops.LineJoin.ROUND_JOIN,3)
            p.convertConicsToQuads(0.3)
        paths.append(p)
    return paths


def union(paths):
    combined=pathops.Path()
    pathops.union(paths,combined.getPen())
    return combined


def native_outline():
    silhouette=union(paths_for(LEAVES,False)+paths_for(STEMS,True))
    veins=union(paths_for(VEINS,True))
    return pathops.op(silhouette,veins,pathops.PathOp.DIFFERENCE)


def glyph_drawing():
    units=1640/(760-57)
    path=native_outline()
    pen=SVGPathPen(None)
    path.draw(TransformPen(pen,(units,0,0,-units,60-57*units,1580)))
    return dict(path=pen.getCommands(),advance_width=1760)
