# Mentor 1882

Carl Müller’s design sheet, issued on February 28, 1882 and assigned to
Marder, Luse & Co., names the type **Mentor**. The full alphabet appears
over a repeated setting of the foundry’s name. The original drawing has a
capital alphabet with Æ and Œ. The last three diamond devices are ornaments.

## Drawing

The first patent image measures 2,560 by 3,300 pixels. The windows in
`mentor_ink.py` use this sheet at native resolution. Its top row rises by
about 62 pixels over 1,600 pixels. Level the letters by turning each crop
2.23 degrees clockwise. The outlines use a downward grid of 84 steps from
cap line to baseline, scaled to 672 font units. The forked slab, flaring
stem, narrow stroke of N and the deep tail of Q follow the original.

The fine detached lines survive only in patches on the design sheet.
Two commercial impressions show their weight, placement and interruptions.
On page 367 of the Chicago guide, compare the individual parts below the R
of *ROAMING* and the split line under A. The interior edge of G stops before
the spur. In Palmer & Rey, turn the archived image 90 degrees anticlockwise
to see *FIERCE* and the H and S on the last line of printed page 166.
The guide gives a heavier impression. Use a two-step line on the study grid,
usually offset five steps below or to the right. The thin lines are drawn
individually. The few fragments on the punctuation indicate the position
of the reconstructed shade there.

## Preparation

With the dependencies in `requirements-tracing.txt`, run this at the
repository root to make the original import file.

```sh
python collection/mentor-1882/source/mentor_ink.py workspace/Mentor1882-Regular.otf
```

The positioned paths, source windows and pair adjustments are preserved
in `companions.json`, `tracing.json` and `features.fea`. Ordinary builds
use the imported CFF master in `font.ttx`.
