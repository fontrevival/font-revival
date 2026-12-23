"""William F. Capitain's Banquet, drawn on the first sheet of D19,380.

Coordinates refer to the unscaled crop starting at (687, 1310). Positive
y runs down the sheet until the final placement in font units.
"""
import pathops
from fontTools.misc.bezierTools import (calcCubicParameters, calcQuadraticParameters,
                                      solveQuadratic, splitCubicAtT, splitQuadraticAtT)
from fontTools.pens.basePen import BasePen
from fontTools.svgLib.path import parse_path
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen


def ink(data, width=None):
    # Each filled subpath describes a pen stroke. Combine separate strokes
    # as positive ink even where their paths have opposite directions.
    if not width and data.count('M') > 1:
        result = pathops.Path()
        for stroke in data.split('M')[1:]:
            result = pathops.op(result, ink('M' + stroke), pathops.PathOp.UNION)
        return result
    shape = pathops.Path()
    parse_path(data, shape.getPen())
    if width:
        shape.stroke(width, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 3)
        shape.convertConicsToQuads(.03)
    return shape


def fine(data, width=2.25):
    return ink(data, width)


def dot(x, y, r=3.1):
    return ink(f'M{x-r} {y} a{r} {r} 0 1 0 {2*r} 0 a{r} {r} 0 1 0 {-2*r} 0 Z')


def join(parts):
    shape = pathops.Path()
    for part in parts:
        shape = pathops.op(shape, part, pathops.PathOp.UNION)
    # Delete the enclosed seams where pen strokes overlap their shaded edges.
    result = pathops.Path()
    for contour in shape.contours:
        if contour.area < .02 or (contour.clockwise and contour.area < 24):
            continue
        result.addPath(contour)
    return result


def upper():
    yield 'A', [
        fine('M106 34 C95 48 130 43 154 37 Q196 26 205 39 Q209 49 201 46'),
        dot(106, 34), dot(201, 44),
        ink('M103 37 C110 48 158 30 187 31 C154 30 116 54 103 37 Z '
            'M117 42 Q108 111 98 126 Q106 120 113 86 L120 42 Z '
            'M130 41 L140 112 H146 L135 40 Z'),
        fine('M111 86 Q125 82 138 71 M110 91 Q127 87 138 77'),
    ]
    yield 'B', [
        fine('M234 44 C221 44 232 29 254 32 C275 34 304 45 328 36 '
             'M286 67 C316 74 324 67 327 37 M309 72 C290 79 293 58 312 68 '
             'C356 90 312 140 285 115 C269 96 299 73 308 93 Q313 109 298 106 Q292 104 294 101'),
        dot(234, 44), dot(294, 102, 2),
        ink('M229 40 Q234 24 278 36 Q310 44 329 36 Q319 43 287 39 '
            'C261 35 238 26 229 40 Z M324 38 Q324 62 315 67 Q327 65 329 36 Z '
            'M297 44 L298 101 Q303 96 303 44 Z '
            'M312 68 C350 99 305 139 282 111 C302 140 328 113 332 95 Q327 75 312 68 Z'),
    ]
    yield 'C', [
        fine('M444 129 C386 114 390 33 431 34 C466 34 464 82 434 78 '
             'C409 74 424 38 441 52 Q449 65 436 62'),
        ink('M413 41 C387 75 400 112 438 127 C413 117 400 104 396 76 Q401 54 413 41 Z '
            'M433 109 L432 82 Q432 66 438 61 Q436 74 438 106 Z'),
        dot(436, 62),
    ]
    yield 'D', [
        fine('M474 35 C455 35 478 55 513 44 C598 24 602 123 547 121 '
             'C505 119 520 70 549 78 C569 82 565 111 543 106 Q533 102 542 93'),
        ink('M468 36 C467 62 539 24 562 50 C544 26 471 61 468 36 Z '
            'M544 58 L545 100 Q549 96 549 58 Z '
            'M555 44 C595 60 583 130 539 119 Q575 129 586 82 Q581 53 555 44 Z'),
        dot(474, 35), dot(543, 93, 2.5),
    ]
    yield 'E', [
        fine('M665 36 C667 48 691 29 709 37 C714 39 720 47 711 50 Q702 52 705 46 '
             'M705 36 C730 41 751 61 771 40 Q775 36 771 36 '
             'M665 88 Q674 74 703 63 M700 57 Q700 64 705 70 '
             'M662 114 C680 104 700 130 716 114 Q724 102 711 96 C695 90 693 116 707 109 Q711 108 708 104'),
        dot(665, 36), dot(771, 36), dot(706, 46, 2.3), dot(707, 104),
        ink('M675 40 L675 101 Q676 113 661 114 Q674 109 691 117 '
            'Q679 111 681 101 L681 39 Z M664 89 L678 76 L702 61 L703 66 Q684 71 664 89 Z '
            'M754 49 Q768 49 774 37 C775 47 766 51 754 49 Z'),
    ]
    yield 'F', [
        fine('M807 42 C830 50 908 21 911 45 Q911 50 906 48'),
        ink('M805 40 Q814 43 860 37 C849 40 815 50 805 43 Z '
            'M825 43 L825 101 Q825 122 813 132 Q829 125 830 102 L831 42 Z '
            'M809 99 Q824 84 849 71 L849 76 Q825 88 809 99 Z'),
        dot(807, 42, 2.6), dot(906, 48, 2.5),
    ]
    yield 'G', [
        fine('M1033 36 C1046 30 1042 48 1017 45 C994 42 963 32 946 57 '
             'C911 111 974 132 983 111 M994 78 C988 85 963 69 954 84 '
             'C945 101 969 115 972 98 Q974 89 965 91'),
        ink('M976 41 Q943 41 932 84 Q941 119 965 120 C925 107 940 44 976 41 Z '
            'M981 80 Q984 86 981 124 L986 128 V80 Z M979 80 Q994 85 996 77 L991 75 Q990 81 979 80 Z'),
        dot(1033, 36), dot(965, 91, 2.5),
    ]
    yield 'H', [
        fine('M1083 43 C1073 58 1113 47 1135 41 C1175 31 1190 38 1187 49 Q1186 56 1180 51 '
             'M1095 86 Q1114 81 1126 68 M1095 91 Q1114 87 1127 74'),
        ink('M1081 46 Q1087 55 1140 40 Q1102 55 1089 52 Z '
            'M1094 50 L1092 104 Q1091 124 1083 133 Q1098 127 1098 101 L1099 49 Z '
            'M1125 45 L1124 115 L1128 117 L1129 44 Z'),
        dot(1083, 43), dot(1181, 51),
    ]
    yield 'I', [
        fine('M119 189 Q116 199 138 186'),
        ink('M116 188 Q118 195 127 189 Q125 190 125 202 V266 L131 265 V194 '
            'Q131 190 138 186 Q119 197 116 188 Z'), dot(119, 189),
    ]
    yield 'J', [
        fine('M218 188 Q215 199 236 185'),
        ink('M218 191 Q223 193 223 201 V256 Q224 273 213 282 Q229 277 229 255 '
            'V196 Q229 190 236 185 Q222 194 218 191 Z'), dot(218, 188),
    ]
    yield 'K', [
        fine('M340 190 C360 201 393 177 411 186 Q422 193 410 197 '
             'M319 242 L354 192'),
        ink('M337 189 Q361 194 382 186 Q366 194 343 193 Z '
            'M315 192 L315 257 Q315 277 308 282 Q320 280 321 255 V190 Z '
            'M328 212 L331 212 L356 268 L350 268 Z M323 238 L350 192 H355 Z'),
        dot(340, 190, 2.6), dot(410, 196),
    ]
    yield 'L', [
        fine('M444 191 Q439 201 480 186 M442 266 C461 259 479 282 491 269 '
             'C506 251 479 241 476 254 Q474 266 483 262'),
        ink('M440 190 Q450 196 480 185 Q463 193 456 196 L445 196 Z '
            'M455 194 L455 255 Q455 264 444 266 Q455 264 467 270 '
            'Q461 266 461 255 V192 Z'), dot(444, 191), dot(483, 262),
    ]
    yield 'M', [
        fine('M578 189 C573 198 600 198 628 194 S681 187 696 200'),
        ink('M576 190 C578 205 646 191 672 192 Q645 188 621 193 Q580 199 576 190 Z '
            'M592 197 C585 223 585 278 572 284 Q582 284 586 257 L596 197 Z '
            'M604 197 L603 267 L609 269 V196 Z M617 196 L628 268 L633 270 L622 196 Z'),
        dot(578, 189),
    ]
    yield 'N', [
        fine('M753 191 C773 200 803 180 821 190 Q833 198 821 199 '
             'M734 199 V260 Q734 275 724 283'),
        ink('M725 196 Q735 198 740 190 Q738 196 742 205 L766 265 L767 270 L764 269 L735 202 Q734 198 725 199 Z '
            'M763 193 L764 269 L767 270 L766 193 Z '
            'M754 189 Q772 194 803 187 Q774 197 754 193 Z'),
        dot(754, 191, 2.45), dot(822, 199),
    ]
    yield 'O', [
        fine('M873 210 C866 183 902 176 905 228 C907 283 864 287 865 231 '
             'C865 191 901 202 886 212 M873 208 C875 220 891 226 887 240'),
        ink('M872 207 Q864 209 860 232 Q864 262 875 268 Q858 237 872 207 Z '
            'M895 193 C906 210 906 253 896 264 Q907 252 910 231 Q906 205 895 193 Z'),
        dot(886, 212),
    ]
    yield 'P', [
        fine('M960 190 C945 191 959 206 995 198 M1039 244 '
             'C1010 241 1010 211 1032 210 C1052 209 1051 234 1036 231 Q1026 230 1032 222'),
        ink('M953 191 Q954 205 1005 195 Q966 203 958 199 Z '
            'M1035 201 L1034 255 Q1036 280 1022 287 Q1039 284 1039 254 V222 Z '
            'M994 197 C1047 185 1066 200 1070 220 Q1067 248 1039 245 L1039 243 '
            'C1072 245 1076 181 995 199 Z'),
        dot(960, 190), dot(1032, 222, 2.5),
    ]
    yield 'Q', [
        fine('M1153 208 C1147 182 1179 177 1186 220 C1195 275 1152 293 1146 239 '
             'C1142 192 1178 197 1167 211 M1153 207 C1155 220 1182 235 1156 264'),
        ink('M1152 206 Q1144 215 1141 233 Q1145 261 1156 268 Q1139 239 1152 206 Z '
            'M1178 196 C1186 218 1187 252 1174 267 Q1188 257 1191 233 Q1188 208 1178 196 Z '
            'M1154 265 C1167 253 1178 275 1188 274 L1188 280 C1178 280 1168 255 1154 265 Z'),
        dot(1167, 211),
    ]
    yield 'R', [
        fine('M144 350 C130 347 146 331 180 338 S222 346 234 338 '
             'M233 339 C240 378 218 382 208 377 Q201 369 210 368'),
        ink('M138 346 C148 321 211 359 235 337 Q198 349 169 337 Q141 333 138 346 Z '
            'M200 348 L200 404 Q200 424 189 433 Q204 430 205 405 V346 Z '
            'M229 341 Q238 374 213 379 Q244 376 233 338 Z '
            'M222 366 Q224 374 234 422 H240 Q228 382 224 366 Z'),
        dot(144, 350), dot(210, 368),
    ]
    yield 'S', [
        fine('M328 432 C356 417 344 396 330 381 '
             'C296 342 345 327 352 349 C359 373 321 366 335 350 Q341 346 341 353'),
        ink('M323 344 C302 384 364 395 328 432 C354 416 350 396 330 377 '
            'Q314 360 323 344 Z'), dot(341, 353),
    ]
    yield 'T', [
        fine('M417 342 Q426 350 468 340 C510 330 522 342 517 348 Q515 351 513 347'),
        ink('M414 341 C435 348 466 334 493 336 Q469 337 447 345 Q420 351 414 341 Z '
            'M444 345 V403 C444 419 443 423 435 431 Q449 428 450 399 V344 Z'),
        dot(417, 342), dot(514, 347, 2.6),
    ]
    yield 'U', [
        fine('M594 405 C565 437 550 404 559 387 C598 319 523 337 544 362 '
             'C554 372 570 356 555 350 Q549 349 551 355'),
        ink('M567 373 C561 390 550 402 573 418 Q548 410 554 390 Z '
            'M592 349 L592 418 L597 420 V345 Z'), dot(551, 355),
    ]
    yield 'V', [
        fine('M696 343 C713 350 769 331 782 346 M717 345 L706 421 M690 427 Q684 420 719 422'),
        ink('M681 344 L685 347 L698 420 L692 421 Z M695 341 Q706 346 745 340 '
            'Q706 349 693 344 Z M689 424 Q691 417 718 421 Q692 422 690 428 Z'),
        dot(690, 426, 2.7), dot(696, 343, 2.4),
    ]
    yield 'W', [
        fine('M849 342 C872 332 937 366 938 342 M872 342 L860 423 '
             'M835 423 L842 373 M835 373 H848 M813 430 C803 421 855 422 873 425'),
        ink('M808 345 L813 347 L826 423 H821 Z M841 372 L844 373 L850 423 H846 Z '
            'M847 340 Q866 336 891 345 Q856 341 846 344 Z '
            'M808 428 Q811 418 866 423 Q819 423 808 428 Z'),
        dot(849, 342, 2.5), dot(936, 342), dot(813, 430),
    ]
    yield 'X', [
        fine('M963 343 Q957 352 984 348 M964 419 L1001 348'),
        ink('M965 347 Q971 347 973 354 L1004 420 L999 419 L971 358 Q967 348 965 347 Z '
            'M964 417 L1001 346 Q1002 351 998 356 L964 421 Z'),
        dot(963, 343),
    ]
    yield 'Y', [
        fine('M1077 345 C1072 367 1160 329 1172 348 Q1176 354 1170 355 M1126 345 L1108 387'),
        ink('M1074 346 C1076 360 1118 343 1147 343 Q1134 340 1090 349 '
            'Q1075 351 1074 346 Z M1088 351 L1105 386 L1105 413 Q1105 426 1100 434 '
            'Q1111 430 1111 408 V386 L1094 350 Z'), dot(1077, 345), dot(1170, 355),
    ]
    yield 'Z', [
        fine('M570 504 C565 495 581 497 576 509 C570 522 550 509 563 494 '
             'C573 483 589 500 615 489 L568 540 C600 507 640 543 588 570 Q569 578 570 581'),
        ink('M558 506 Q562 478 595 490 Q603 493 615 489 Q604 501 580 492 Q563 487 558 506 Z '
            'M573 535 C610 503 635 554 578 574 Q628 544 599 529 Q586 523 573 535 Z '
            'M585 571 Q572 575 567 584 L572 584 Q572 579 585 571 Z'),
        dot(570, 504),
    ]
    yield '&', [
        fine('M697 507 Q716 508 725 496 C723 518 682 536 701 562 '
             'C716 583 743 556 720 549 Q708 547 715 558 M698 507 L724 532 Q740 511 746 529'),
        ink('M725 494 Q724 511 694 507 Q717 506 725 494 Z '
            'M721 510 C716 523 685 550 706 566 Q689 555 701 533 Z '
            'M710 516 L725 534 L731 526 Q724 533 710 516 Z'),
        dot(716, 558), dot(744, 530),
    ]


def lower():
    yield 'a', [
        fine('M176 666 Q188 659 194 674 L205 701 M197 683 '
             'C186 675 166 682 173 696 C179 710 205 696 192 689 Q189 687 189 692'),
        ink('M174 665 Q187 658 195 673 L206 701 H202 '
            'C193 679 193 660 174 667 Z M177 681 Q168 696 183 702 Q162 701 174 683 Z'),
        dot(176, 666, 2.15), dot(190, 692, 2),
    ]
    yield 'b', [
        ink('M256 642 L261 641 V701 L256 699 Z M281 665 '
            'C292 676 284 699 274 701 Q287 702 290 682 Q288 668 281 665 Z'),
        fine('M259 670 Q276 655 285 672 C298 699 258 713 261 690 Q264 684 269 690'),
        dot(269, 690, 2.25),
    ]
    yield 'c', [
        fine('M364 674 Q354 656 342 673 C330 693 353 715 365 697'),
        ink('M349 666 C335 678 340 706 360 702 C339 712 325 672 349 666 Z'), dot(364, 674, 2.2),
    ]
    yield 'd', [
        ink('M441 642 L445 643 V705 L441 703 Z M425 666 Q417 668 411 688 '
            'Q415 703 429 705 C413 698 415 677 425 666 Z'),
        fine('M443 695 C422 721 403 682 423 669 C439 659 445 684 433 678'),
        dot(433, 678, 2),
    ]
    yield 'e', [
        fine('M521 680 Q510 672 501 685 M523 680 C523 658 498 666 497 685 '
             'C495 701 511 709 521 701'),
        ink('M511 665 C495 669 494 701 510 704 C486 700 490 668 511 665 Z '
            'M503 682 Q517 670 524 681 L522 682 Q512 676 503 682 Z'),
        dot(522, 680, 2),
    ]
    yield 'f', [
        fine('M579 677 C563 636 602 639 598 657 C596 668 581 661 589 655 M569 685 L593 669'),
        ink('M580 722 L576 721 V682 Q573 661 575 656 Q576 665 581 674 Z '
            'M569 686 L593 666 L596 670 Z'),
        dot(589, 655, 2.3),
    ]
    yield 'g', [
        fine('M668 657 C655 647 664 684 657 695 Q655 704 645 708 '
             'C692 691 685 726 662 721 Q646 717 641 721 '
             'M661 667 C680 667 677 697 658 695 C639 694 640 667 661 667 Z'),
        ink('M653 667 C643 679 648 692 659 695 C641 695 637 672 653 667 Z '
            'M664 667 C678 677 672 693 661 695 C680 695 682 668 664 667 Z '
            'M645 708 Q673 692 681 711 Q678 720 670 721 '
            'C683 718 681 698 645 708 Z M661 701 L657 706 H653 L656 701 Z'),
        dot(668, 657, 2.5), dot(641, 721, 2.3),
    ]
    yield 'h', [
        ink('M727 645 L732 646 V706 L727 705 Z M746 667 '
            'C766 685 731 706 741 721 C736 708 756 699 759 682 Q758 669 746 667 Z'),
        fine('M729 675 C742 663 756 667 756 682 C756 696 735 709 741 720'),
    ]
    yield 'i', [
        ink('M808 671 L813 667 V707 H810 V671 Z'), dot(812, 649.5, 2.85),
    ]
    yield 'j', [
        ink('M868 669 L872 667 V705 Q872 719 861 723 Q868 717 868 704 Z'), dot(870, 649.5, 2.85),
    ]
    yield 'k', [
        ink('M926 646 L930 647 V708 H926 Z M928 693 L951 663 H955 '
            'Q945 675 928 693 Z M936 681 C955 691 955 712 946 724 '
            'Q973 704 936 681 Z'),
        fine('M928 692 L953 664 M936 682 C955 692 961 712 947 723'),
    ]
    yield 'l', [ink('M1006 646 L1011 647 V708 L1006 707 Z')]
    yield 'm', [
        ink('M1063 668 L1067 670 L1068 708 H1064 Z M1085 668 '
            'Q1096 668 1096 683 V708 H1092 V681 Q1092 671 1085 668 Z '
            'M1111 667 C1120 674 1126 704 1105 720 Q1127 710 1124 683 Q1121 670 1111 667 Z'),
        fine('M1066 675 C1074 667 1086 665 1093 675 Q1112 659 1119 677 Q1130 705 1106 719'),
    ]
    yield 'n', [
        ink('M146 790 L150 793 V829 H146 Z M164 791 C176 794 180 826 157 841 '
            'C182 832 185 794 164 791 Z'),
        fine('M148 799 C172 777 190 813 158 840'),
    ]
    yield 'o', [
        fine('M249 802 C246 793 268 798 269 812 C270 837 235 836 237 812 '
             'Q237 795 253 793'),
        ink('M253 793 C235 794 236 830 257 831 C227 833 229 793 253 793 Z '
            'M262 800 Q278 818 259 831 Q272 818 262 800 Z'),
        dot(249, 802, 2.3),
    ]
    yield 'p', [
        ink('M328 795 L333 793 V849 L328 847 Z M349 792 Q371 805 335 830 '
            'Q359 822 360 804 Q359 795 349 792 Z'),
        fine('M328 800 C353 780 370 808 341 825 Q331 831 325 833'),
    ]
    yield 'q', [
        ink('M443 795 L447 793 V851 L443 849 Z M432 795 Q420 795 415 813 '
            'Q418 833 433 832 Q409 823 432 795 Z'),
        fine('M445 795 C409 793 410 835 436 830 C451 827 433 812 434 823'),
        dot(434, 823, 2.3),
    ]
    yield 'r', [
        ink('M510 794 L515 797 V833 L510 831 Z M531 797 '
            'Q540 803 534 810 Q532 812 528 811 Q535 808 531 797 Z'),
        fine('M512 802 C528 786 543 803 532 810 Q521 815 524 805 Q525 801 529 805'),
        dot(529, 805, 2.1),
    ]
    yield 's', [
        fine('M614 804 C623 797 605 792 597 798 C585 812 618 812 619 821 '
             'C622 836 590 837 592 823 Q593 817 598 822'),
        ink('M597 799 C582 814 623 807 616 829 C624 816 576 818 597 799 Z '
            'M606 795 Q625 797 617 805 L613 805 Q620 797 606 795 Z'),
        dot(614, 804, 2.25), dot(598, 823, 2.6),
    ]
    yield 't', [
        ink('M685 783 L690 784 L689 832 L685 834 Z M679 807 L698 793 L699 796 Z'),
        fine('M680 806 L698 795', 1.8),
    ]
    yield 'u', [
        fine('M762 782 C780 790 743 819 761 831 Q771 839 782 827'),
        ink('M764 802 C755 822 759 835 771 834 Q741 833 764 802 Z M780 797 L783 795 V832 L780 834 Z'),
        dot(762, 783, 2.2),
    ]
    yield 'v', [
        fine('M865 781 C878 783 878 806 857 834'),
        ink('M843 797 L848 800 L858 831 L856 836 Z M865 779 Q876 779 875 800 Q873 786 865 783 Z'),
        dot(865, 781, 2.35),
    ]
    yield 'w', [
        fine('M936 779 C955 788 920 829 947 835 Q963 837 962 821 '
             'M962 820 C965 846 1000 835 986 799'),
        ink('M942 794 C939 816 927 832 952 836 Q922 835 942 794 Z '
            'M960 807 L964 805 V825 L962 829 L960 824 Z M985 798 Q996 825 981 833 Q993 824 985 798 Z'),
    ]
    yield 'x', [
        ink('M1047 836 L1081 789 L1084 788 L1050 836 Z '
            'M1049 797 L1054 799 L1079 835 H1074 Z'),
    ]
    yield 'y', [
        fine('M1132 796 C1155 804 1124 834 1149 836 Q1161 838 1166 820 '
             'M1166 820 Q1182 859 1155 852 Q1149 849 1142 851'),
        ink('M1142 805 C1146 824 1128 835 1157 835 Q1128 845 1142 805 Z '
            'M1164 800 L1168 798 V826 Q1181 851 1159 853 Q1176 850 1164 824 Z'),
        dot(1132, 796, 2.1), dot(1142, 851, 2.1),
    ]
    yield 'z', [
        fine('M145 934 C149 936 150 931 149 922 H175 L153 948 C179 931 182 952 165 962 Q149 970 150 974'),
        ink('M148 920 H176 L174 923 H148 Z M175 920 L171 922 L151 947 L154 947 Z '
            'M158 944 C183 926 185 958 159 966 Q184 944 158 944 Z M148 975 L150 970 L154 975 Z'),
    ]
    yield 'th', [
        ink('M231 905 L236 903 V958 L231 957 Z M255 902 L260 899 V959 L255 957 Z '
            'M219 936 L285 903 L290 905 L221 937 Z M275 919 C306 937 257 960 273 975 '
            'C262 959 296 934 275 919 Z'),
        fine('M258 929 Q281 908 285 935 C285 947 262 964 273 974'),
    ]

def figures():
    yield '$', [
        fine('M365 910 C357 898 328 904 342 918 C351 927 367 931 366 947 '
             'C366 966 327 966 337 943 Q341 935 353 937'),
        fine('M349 899 V969 M353 899 V969', 1.35),
        ink('M338 911 C338 900 357 899 365 910 Q358 904 344 907 Z '
            'M339 912 C344 923 370 927 369 948 Q369 954 358 959 '
            'C370 940 355 930 344 921 Z M335 949 Q335 935 353 934 V939 Q340 936 335 949 Z'),
    ]
    yield '1', [
        fine('M424 913 L436 903'),
        ink('M432 906 L437 901 V960 L432 959 Z'),
    ]
    yield '2', [
        fine('M496 962 C496 945 525 935 526 919 C527 899 495 899 499 916 '
             'C502 928 520 922 513 914 M498 956 C508 948 525 969 527 948'),
        dot(512, 915, 2.55),
        ink('M517 906 Q528 910 528 919 C528 935 506 942 498 955 '
            'C506 938 533 928 517 906 Z M496 958 C504 946 516 964 524 954 '
            'C517 968 507 953 496 958 Z'),
    ]
    yield '3', [
        fine('M583 933 C597 932 609 924 601 911 C592 897 571 910 582 919 '
             'Q591 924 592 915 M585 933 C607 926 619 965 576 972'),
        dot(591, 915, 2.45),
        ink('M591 905 C610 906 613 927 591 932 Q610 915 591 905 Z '
            'M591 932 C614 933 612 965 583 970 C605 962 606 941 591 932 Z'),
    ]
    yield '4', [
        fine('M661 904 C675 912 660 936 655 945 H687', 2.5),
        ink('M659 903 C677 896 668 927 661 932 Q670 909 659 903 Z M674 914 L678 915 V962 L674 961 Z'),
    ]
    yield '5', [
        fine('M739 907 V934 C742 921 764 924 762 944 C761 960 747 968 735 972 '
             'M739 908 Q753 911 761 907 V918'),
        ink('M738 906 Q748 909 762 907 L761 911 Q752 913 739 910 Z '
            'M740 931 C747 918 765 928 765 943 Q765 957 746 968 C767 951 761 921 740 931 Z'),
    ]
    yield '6', [
        fine('M839 905 C805 912 811 963 832 963 C849 963 850 933 833 935 Q822 937 830 947'),
        ink('M819 919 C815 935 815 950 826 961 Q803 950 819 919 Z '
            'M839 936 C827 934 827 945 833 949 C821 949 822 931 839 936 Z'),
    ]
    yield '7', [
        fine('M889 915 V907 Q901 910 914 907 C914 922 881 959 899 970'),
        ink('M888 905 Q900 909 915 905 L913 910 Q899 913 888 909 Z '
            'M905 928 C894 949 892 962 899 970 C882 971 892 947 905 928 Z'),
    ]
    yield '8', [
        fine('M967 907 H993 C993 929 965 934 965 950 C965 969 992 968 992 950 '
             'C992 933 967 930 967 907 Z'),
        ink('M966 906 H994 V910 H966 Z M980 929 Q948 955 978 965 '
            'Q958 955 980 931 Q1000 951 980 965 Q1010 953 980 929 Z'),
    ]
    yield '9', [
        fine('M1041 975 C1079 958 1083 908 1052 908 C1036 908 1040 942 1058 934 Q1065 931 1063 923'),
        ink('M1059 910 C1091 923 1070 967 1041 976 C1062 963 1081 933 1059 910 Z '
            'M1054 935 Q1062 933 1061 923 Q1066 919 1065 926 Q1065 936 1054 935 Z'),
    ]
    yield '0', [
        fine('M1131 910 C1158 899 1160 963 1137 965 C1119 966 1119 921 1134 915'),
        ink('M1138 908 Q1170 927 1142 964 Q1159 930 1138 908 Z M1127 920 L1135 913 L1134 917 Z'),
    ]
    yield '.', [dot(438, 1088.5, 3.25)]
    yield ',', [ink('M501 1086 H507 Q505 1098 499 1106 L498 1105 Q501 1097 501 1086 Z')]
    yield ':', [dot(576, 1064), dot(576, 1090)]
    yield ';', [dot(647, 1062), ink('M645 1088 H650 Q648 1099 643 1108 L642 1107 Q645 1098 645 1088 Z')]
    yield '-', [ink('M707 1069 H727 L729 1072 H707 Z')]
    yield '’', [ink('M789 1034 H793 Q791 1043 785 1051 L784 1050 Q788 1042 789 1034 Z')]
    yield '!', [dot(853.5, 1091.5), ink('M852 1043 H857 L855 1080 H853 Z')]
    yield '?', [
        dot(926, 1091.5),
        fine('M926 1079 C926 1065 941 1061 940 1048 C938 1031 914 1030 913 1046 '
             'C913 1057 932 1056 925 1045'),
        dot(924.5, 1045, 2.3),
        ink('M932 1037 Q955 1049 927 1072 C929 1061 947 1053 932 1037 Z'),
    ]


def alternates():
    """Compact capitals and alternate lowercase sorts from commercial settings.

    In this study grid baseline y = 82, cap height about 81, x-height 40.
    """
    yield 'A.short', [
        fine('M14 4 Q11 11 32 9 L59 7 M28 10 L17 55 Q10 88 2 97 '
             'M17 56 Q36 53 49 39 M16 61 Q35 58 50 45'),
        dot(15, 4),
        ink('M11 6 Q14 11 44 7 L59 6 L59 10 Q30 12 14 11 Z '
            'M41 8 L53 81 L60 82 L47 7 Z M26 9 Q13 76 1 97 Q12 96 20 54 L30 10 Z'),
    ]
    yield 'B.short', [
        fine('M6 4 C2 16 26 12 47 6 Q50 30 32 39 C11 48 3 35 18 36 '
             'C48 36 63 65 41 81 C13 101 -13 64 12 53 C36 42 40 77 16 68'),
        dot(6, 4), dot(16, 68, 2.45),
        ink('M2 5 C7 16 28 8 49 5 Q55 26 29 40 Q46 24 42 12 Q6 20 2 5 Z '
            'M14 16 H21 L20 65 H17 Z M22 37 Q49 44 46 64 Q43 78 27 86 '
            'Q48 84 55 63 Q54 42 22 37 Z'),
    ]
    yield 'D.short', [
        fine('M5 5 Q-5 13 25 12 C83 9 86 81 38 84 C1 85 1 40 28 41 '
             'C52 41 47 73 26 66 Q22 64 22 60'),
        dot(6, 4), dot(22, 60, 2.4),
        ink('M28 12 Q59 18 61 52 Q56 78 40 84 Q66 81 72 53 Q67 15 28 12 Z '
            'M25 23 L33 24 L30 62 H27 Z'),
    ]
    yield 'E.short', [
        fine('M5 6 C22 14 61 -7 59 10 M3 55 L45 28 M37 17 L55 42 '
             'M2 78 C23 70 32 88 55 82 C77 74 59 46 48 58 C38 67 49 76 52 69'),
        dot(6, 6), dot(59, 10), dot(52, 69),
        ink('M4 6 Q19 4 40 3 Q8 15 4 6 Z M15 8 L15 65 Q15 76 2 78 '
            'Q12 75 30 80 Q22 75 22 64 V8 Z M4 54 L44 25 L49 32 Z'),
    ]
    yield 'F.short', [
        fine('M4 5 C20 13 47 -2 66 6 M7 56 L50 28 M44 20 L60 41'),
        ink('M1 4 Q6 8 52 2 Q20 13 1 6 Z'),
        ink('M20 7 V76 Q20 91 13 99 Q27 91 27 75 V7 Z'),
        ink('M8 55 L49 25 L54 32 Z'),
        dot(4, 5),
    ]
    yield 'M.short', [
        fine('M5 4 Q0 13 39 9 Q67 4 78 5 M21 12 Q14 79 3 97'),
        ink('M2 6 Q7 11 43 7 Q71 2 79 4 L79 7 Q40 10 18 15 Q1 13 2 6 Z '
            'M19 11 Q11 86 1 98 Q15 94 24 11 Z'),
        ink('M38 9 L37 82 H44 L45 8 Z'),
        ink('M57 6 L67 82 H74 L63 5 Z'),
        dot(5, 4),
    ]
    yield 'N.short', [
        fine('M1 13 Q12 14 17 6 M13 12 V72 Q13 91 3 99 '
             'M35 4 Q31 15 62 4 M50 10 V82'),
        dot(35, 4),
        ink('M11 12 L16 8 L51 77 V86 Z'),
    ]
    yield 'P.short', [
        fine('M6 4 C-4 15 26 9 37 10 C73 12 80 57 43 60 C6 64 4 21 35 23 '
             'C56 24 51 52 32 39'),
        dot(6, 4), dot(32, 39, 2.55),
        ink('M34 9 H38 L42 69 Q42 92 25 99 Q34 88 34 74 Z '
            'M38 10 Q66 21 65 39 Q59 54 43 60 Q68 60 74 42 Q73 15 38 10 Z'),
    ]
    yield 'R.short', [
        fine('M7 12 C-6 -5 34 10 52 4 C57 17 55 43 38 45 C17 49 16 32 29 34'),
        dot(7, 12), dot(29, 34),
        ink('M2 9 Q4 -1 30 5 Q43 7 54 2 Q61 38 45 43 Q53 36 48 9 '
            'C37 12 5 -1 2 9 Z M14 13 H21 V67 Q22 94 3 99 Q15 89 14 68 Z '
            'M39 30 L42 30 L64 82 H56 Z'),
    ]
    yield 'T.short', [
        fine('M5 5 C21 16 49 -3 76 6'),
        dot(5, 5),
        ink('M2 4 Q21 10 64 3 Q16 17 2 6 Z M32 9 V76 Q32 92 19 99 '
            'Q39 95 39 73 V9 Z'),
    ]
    yield 'V.short', [
        fine('M37 4 Q34 16 60 7 M49 11 L35 82 M10 91 Q3 78 50 84'),
        dot(37, 4), dot(10, 91),
        ink('M1 12 L17 82 H23 L7 13 Z M9 89 Q7 75 48 83 Q14 80 9 89 Z'),
    ]
    yield 'c.alt', [
        fine('M26 98 C-1 76 -4 42 22 42 C39 42 36 65 21 61 Q14 55 23 54'),
        dot(23, 54, 2.6),
        ink('M15 42 Q-13 55 26 99 Q-1 65 15 42 Z M27 43 Q40 52 24 62 Q43 60 27 43 Z'),
    ]
    yield 'e.alt', [
        fine('M35 98 C0 87 4 42 24 42 Q36 42 37 52 L2 75'),
        ink('M20 42 Q-11 66 34 99 Q-4 71 20 42 Z M23 42 Q33 44 34 51.5 '
            'L1 75 L39 53 Q38 40 23 42 Z'),
    ]
    yield 's.alt', [
        fine('M13 98 C31 97 30 79 17 68 C-2 54 7 41 18 41 C36 41 31 64 19 57 Q14 54 20 51'),
        dot(20, 51, 2.3),
        ink('M7 48 C-6 67 30 76 23 92 C35 74 2 65 7 48 Z'),
    ]
    yield 't.swash', [
        fine('M2 50 C22 48 47 24 64 33 Q72 40 63 42'),
        dot(63, 42, 2.35),
        ink('M12 32 H16 V82 H12 Z M1 50 L17 44 V47 L1 52 Z'),
    ]


# The chart slopes across rows, and several stems end above or below the
# writing line. Each reference level is set on the body of the letter.
BASE = dict(zip(
    'ABCDEFGHIJKLMNOPQRSTUVWXYZ&',
    [113, 113, 111, 114, 116, 116, 115, 120, 266, 266, 267, 267, 269,
     269, 269, 269, 270, 419, 417, 417, 419, 420, 420, 420, 424, 566, 571],
    strict=True,
))
BASE.update(zip('abcdefghijklmnopqrstuvwxyz',
                [702, 702, 704, 704, 705, 705, 706, 706, 707, 707, 708, 708, 708,
                 830, 831, 832, 832, 833, 834, 833, 834, 834, 835, 836, 836, 960],
                strict=True))
BASE.update(zip('$1234567890.,:;-’!?', [
    959, 960, 961, 962, 962, 963, 963, 963, 964, 964, 965,
    1092, 1092, 1093, 1093, 1093, 1093, 1094, 1094
], strict=True))
BASE['th'] = 959
SIDES = {
    'I': (25, 22), 'J': (32, 28), 'X': (34, 34), 'T': (26, 35), 'Y': (30, 35),
    'f': (23, 30), 'g': (25, 25), 'i': (62, 57), 'j': (30, 54), 'l': (65, 64),
    'p': (32, 44), 't': (20, 35), 'v': (33, 38), 'w': (29, 40), 'x': (30, 26),
    'y': (30, 35), 'th': (15, 33), '1': (48, 82), '7': (39, 58),
    '.': (55, 64), ',': (46, 58), ':': (82, 82), ';': (70, 77),
    '’': (41, 45), '!': (88, 76), '?': (56, 47), '-': (60, 60),
}
METRICS = dict(cap_height=813, x_height=397, ascent=880, descent=-226,
               win_ascent=880, win_descent=226, line_gap=125)
SHEET = 'reference/us-design-patent-D19380-native-sheet-1.png'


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


SHORT = 'ABDEFMNPRTV'
SWASH = 'ces'


def extras():
    result = {}
    for name, parts in alternates():
        shape = join(parts)
        x, _, right, _ = shape.bounds
        side = 41 if name.endswith('.short') else 47
        pen = SVGPathPen(None)
        shape.draw(TransformPen(ExtremaPen(pen), (10, 0, 0, -10, side - 10*x, 820)))
        result[name] = dict(path=pen.getCommands(), advance_width=2*side + round(10*(right-x)),
                            preserve_commands=True, preserve_coordinates=True)
    return result


def outlines():
    """Return positioned pen drawings and corresponding review windows."""
    from math import ceil, floor
    drawings = {' ': dict(path='', advance_width=282)}
    windows = {}
    for ch, parts in (*upper(), *lower(), *figures()):
        shape = join(parts)
        x, y, right, bottom = shape.bounds
        lo, hi = SIDES.get(ch, (41, 41) if ch.isupper() else (47, 47))
        pen = SVGPathPen(None)
        shape.draw(TransformPen(ExtremaPen(pen), (10, 0, 0, -10, lo - 10*x, 10*BASE[ch])))
        drawings[ch] = dict(path=pen.getCommands(), advance_width=lo + round(10*(right-x)) + hi,
                            preserve_coordinates=True, preserve_commands=True)
        windows[ch] = dict(file=SHEET,
                           box=[684+floor(x), 1307+floor(y), 690+ceil(right), 1313+ceil(bottom)],
                           baseline=1310+BASE[ch])
    assert set(BASE) == set(windows)
    return drawings, windows


# A cap's entire flourish fits inside its advance even with kerning disabled.
# These limits end where the stroke passes below 650 units above the baseline.
FORWARD = dict(A=595, E=528, F=592, G=450, H=565, K=606, M=625, N=602,
               T=655, V=610, W=640, Y=508)
BACKWARD = dict(B=500, D=520, P=603, R=495)


def positioning(drawings, glyph_name):
    """Share the space above short letters without colliding over short runs."""
    low = [c for c in drawings if c not in '&$' and not c.isupper()]
    drawings = drawings | extras()
    low.extend([c + '.alt' for c in SWASH] + ['t.swash'])

    def name(c):
        if c == 'th':
            return 't_h'
        return c if len(c) > 1 else glyph_name(c)

    text = ['languagesystem DFLT dflt;', 'languagesystem latn dflt;', '',
            'feature dlig { sub t h by t_h; } dlig;', '',
            'feature ss01 {', '  featureNames { name "Short capital flourishes"; };',
            *[f'  sub {c} by {c}.short;' for c in SHORT], '} ss01;', '',
            'feature ss02 {', '  featureNames { name "Descending c, e and s"; };',
            *[f'  sub {c} by {c}.alt;' for c in SWASH], '} ss02;', '',
            'feature swsh { sub t by t.swash; } swsh;', '']
    # Each tuple is a set of consecutive minimum advances. The first match
    # wins. Four of the narrowest characters already cover the longest curl.
    spans = [(620,), (170, 490), (490, 170), (250, 405), (405, 250), (335, 335),
             (170, 170, 315), (170, 315, 170), (315, 170, 170), (170,)*4,
             (250, 335), (335, 250), (170, 405), (405, 170), (170, 170, 220),
             (170, 220, 170), (220, 170, 170), (490,), (170,)*3, (170, 335), (335, 170),
             (250, 250), (170, 250), (250, 170), (405,), (170, 170), (335,), (250,), (220,), (170,)]
    # Where two capitals face one another, allow the leading cap its maximum
    # reach first. The other may tuck under the space still unoccupied.
    common = [(335,)*4, (250,)*5, (170,)*7, (335,)*3 + (170,), (170,) + (335,)*3,
              (405,)*3, (335, 335, 250, 250), (250, 250, 335, 335), (335,)*3,
              (170,)*6, (335, 335, 250), (335, 250, 335), (250, 335, 335), (170,)*5]
    for t in sorted({w for run in spans+common for w in run}):
        letters = [name(c) for c in low if drawings[c]['advance_width'] >= t]
        text.append(f'@min{t} = [{" ".join(letters)}];')
    for label, limits, back in [('Right', FORWARD, False), ('Left', BACKWARD, True)]:
        text.append(f'@{label} = [{" ".join(limits)}];')
        rules, amounts = [], {}
        def adjust(run, shared):
            total = min(max(limits.values()), sum(run) - (max(FORWARD.values()) if shared else 0))
            if total <= 0:
                return
            key = f'{label}{total}'
            amounts[key] = total
            context = ' '.join(f'@min{n}' for n in run)
            mark = f"@{label}' lookup {key}"
            rules.append('  pos ' + (' '.join([context, mark] if back else [mark, context])) + ';')
        if back:
            for run in sorted(common, key=sum, reverse=True):
                adjust(run, True)
            for n in range(1, 8):
                rules.append('  ignore pos @Right ' + '@min170 '*n + "@Left';")
        for run in sorted(spans, key=sum, reverse=True):
            adjust(run, False)
        for key, limit in amounts.items():
            text.append(f'lookup {key} {{')
            for letter, overhang in limits.items():
                delta = -min(overhang, limit)
                shift = f'<{delta} 0 {delta} 0>' if back else str(delta)
                text.append(f'  pos {letter} {shift};')
            text.append(f'}} {key};')
        text += [f'lookup Set{label} {{', *rules, f'}} Set{label};', '']
    text += ['feature kern {', '  lookup SetRight;', '  lookup SetLeft;', '} kern;', '']
    return '\n'.join(text)


def master(family, output):
    import trace_specimen as tracing
    drawings, windows = outlines()
    features = positioning(drawings, tracing.glyph_name)
    ligature = drawings.pop('th')
    tracing.assemble(family, drawings, {"'": '’'}, output, features, METRICS, {'t_h': ligature} | extras())


if __name__ == '__main__':
    import sys
    from pathlib import Path
    family = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(family.parents[1] / 'scripts'))
    master(family, Path(sys.argv[1]))
