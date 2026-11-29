# Lindsay Old Style No. 2 tracing

The Lindsay Type Foundry specimen gives a complete 8-point showing of
Old Style No. 2 on archive leaf 73. The left specimen column ends with the
regular capital alphabet and ampersand. The right column ends with the
separate small-capital alphabet and the ten old-style figures. The letters
from the prose and verse are upright. “Judgment”, “questions”,
“extraordinary” and “frenzy” provide the less common lowercase letters.

The Nonpareil showing on leaf 69 gives another alphabet and figure row
under the same No. 2 name. Its clearer uppercase X has the same crossing
stroke and terminal shapes as the 8-point letter. It supplies the master
X, registered to the 8-point cap height. The family name dates the
specimen. The printed body sizes identify the source impressions.

[tracing.json](tracing.json) gives the selected rectangles in unchanged JP2
pixels, the per-crop ink thresholds, and source locators. Typical straight
capitals set the scale. Separate row baselines account for small variations
in the alignment of the printed forms. Upright letters, the natural
descenders and the uneven heights of the old-style figures carry through
to the digital master. The small-capital substitutions use their own
traced impressions. The preparation interpolates the native grayscale
pixels before tracing and thresholds each outline from its local ink
strength. The recipe records the limited regions in which the pale edges
require a higher threshold. The trace fits the recovered strokes to cubic
curves. A short smoothing fit follows the measured round outlines in O,
o, 0 and small-cap O, keeping their outside dimensions and placement.

Recreate the CFF preparation with the normal tracing requirements and
Potrace 1.16. Run the command from the top of the collection repository.

```sh
PYTHONPATH=scripts python collection/lindsay-old-style-no2-1890/source/prepare.py --output workspace/LindsayOldStyleNo2-1890-Regular.otf
```

The shared release build uses the imported static master.
