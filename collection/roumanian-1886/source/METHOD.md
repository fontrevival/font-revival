# Roumanian 1886

William F. Capitain’s United States design patent D17,004 was issued on
November 30, 1886 and assigned to Marder, Luse & Co. The plate supplies
the complete alphabet, figures and punctuation. The named settings on
page 63 of the Chicago abridged specimen and page 368 of the purchasing
guide identify the face. Compare the pointed sides of O, the diamond in
the bar of H and the curved arm and leg of R.

## Construction

Set the top of the solid face at 0 and the bottom at 60, counting down
the sheet. Keep the variation in width and the dips of rounded letters.
On the large MILE setting the solid stems stand about 215 pixels tall
and the separate line about 20 pixels below them. The drawing uses a
six-step drop and a 1.55-step stroke. Compare the lines inside B, R and D
in *7 BIRD* with those inside *NOBLE MAN*. Where the displaced edge
enters the solid face, join the strokes. Leave the open ends beside I
and below its left foot.

Follow the patent for the curved tail inside Q, the double bar of the
dollar sign and the shape of the punctuation. Continue faint sections
of shadow at the same weight. The figure 4 in *DELIGHT* confirms that
the diagonal line runs up into its counter. Treat the two ornaments
drawn after the question mark separately.

## Preparation

The drawing file holds the native source windows, paths, spacing and
pair adjustments. With the packages from `requirements-tracing.txt`,
prepare the OTF for import by running

```sh
python collection/roumanian-1886/source/roumanian_ink.py workspace/Roumanian1886-Regular.otf
```

Normal builds use the editable master in `font.ttx`. The positioned
drawings in `companions.json` correspond to the windows in `tracing.json`.
