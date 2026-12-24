# Thirtieth Series

The *Printers’ Handy Book* of 1876 shows thirteen initials on page 344.
The Boston Type Foundry gives the same designs as Series 12 and prints the
whole alphabet in three rows on page 238. The turn of the vine above A,
the curl beneath the foot of B and the interrupted cross stroke of H help
identify the series. Boston also gives separate prices for a set and for
an individual letter.

The ninth initial has one long stroke with a turned foot. Both settings
go straight from that initial to K. The font maps I and J to the same
outline. No other letter shares an outline. C and E have related scrolls
and different cross strokes. Look for the tail on Q beside the foot of O.

## Reading the impressions

`impressions.json` records 55 locations across the five books. Each
Boston row rises slightly to the right. A linear fit through the tops
and another through the feet give the mean slope for each row. The
study transforms undo that tilt and centre the impressions.

I drew the body and each surrounding line separately on this grid. The
Philadelphia impressions help resolve the curved joins on B and D and
the extent of the fine engraved shadows. Missing stretches of the fine
strokes, particularly in the lower curls of N and W, follow the visible
curvature on either side. Tiny terminal loops and the clearance between
neighbouring lines are interpretations. The faint short lines alongside
the stems are part of the design.

## Drawing and spacing

The main letter sits approximately between 60 and 210 on the study grid.
`initials_30.py` uses twelve font units per division and puts the baseline
at zero. Sidebearings of 120 font units protect the outer curls. The space
is a modern fitting.

Run `initials_30.py --output /path/to/master.otf` in the project environment
to reproduce the input for the import command. The regular build reads
`font.ttx`.
