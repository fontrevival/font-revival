# Earle Type-Writer 1889

Boston Type Foundry’s 1889 specimen prints the Earle Style Type-Writer on p. 96
(archive leaf 102). Its text credits the Central Type Foundry and shows the
face in use, followed by the separate characters. The letters of the adjacent
Original Type-Writer and Type-Writer Design No. 2 come from different designs.
The native Library of Congress scan and its acquisition hash are in
`reference/`. The family name dates the witness.

The complete showing gives A–Z, a–z, ten lining figures, punctuation, fractions,
two currency signs and three cancellation sorts. The opening parenthesis and
left single quotation mark are traced from the prose above the character list.
The specimen opens a double quotation with two separately spaced left single
marks. The closing single and double marks also supply ASCII quote aliases.
The font supports the recorded repertoire in `font.json`.

## Registration and tracing

The two alphabet rows use double character spacing. A least-squares fit to the
centres of all the impressions gives 33.65 native pixels per character cell.
The 560-unit digital advance sets a common scale for both axes and matches
the spacing of the letters and figures. Baseline curves fitted to the lower
edges of ordinary upright letters account for slight page curvature across
the alphabet rows. The line of figures shares the capital-row fit with a
measured vertical offset. Its outer marks and the lowercase descenders retain
their measured vertical placement. Flat and rounded letter bottoms register
to zero and minus eight units respectively. A small translation gives tight
letters clearance within their cells. The underscore is centred. These
registration adjustments preserve the source proportions, including the
narrow capital I and the long lowercase descenders.

`tracing.json` records all crop boxes in the original JP2 coordinates, the
fitted cell and baseline measurements, and the per-sort cleanup settings.
Local paper normalization evens the background. The fractions use separately
reviewed thresholds to retain their faint diagonals and small hooks. Clearer
impressions of i, M and the cancelled *and* come from the same page’s prose.
The letter outlines remain static cubic paths. There is no kerning.

## Cancellation sorts

The source prints cancelled *a*, *the* and *and* as typographic examples.
Enable the **Cancelled a** stylistic set (`ss01`) for the letter or
**Discretionary ligatures** (`dlig`) for the two words in selected text.
The word alternates apply only outside adjoining letters, digits and
underscores. They occupy three character cells. The ordinary default text
is unaffected.

## Preparing the editable master

Run from the repository root with the pinned Python dependencies and Potrace
1.16 installed:

```sh
python collection/earle-type-writer-1889/source/prepare.py --output workspace/EarleTypeWriter1889-Regular.otf
python scripts/fontrevival.py import earle-type-writer-1889 workspace/EarleTypeWriter1889-Regular.otf
python scripts/fontrevival.py sizecheck earle-type-writer-1889
python scripts/fontrevival.py build earle-type-writer-1889
```

Use `--replace` only to update an existing master intentionally. The normal
build uses `source/font.ttx` and needs no tracer. The source comparison PDF
pairs the imprints with the outlines, including the full punctuation set.
