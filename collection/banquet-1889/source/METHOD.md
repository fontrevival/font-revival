# Banquet 1889

William F. Capitain’s U.S. design patent D19,380, issued on October 29, 1889,
assigns the type to Marder, Luse & Co. in Chicago. The patent shows both
alphabets, ten figures, ten other printing characters and a joined **th**.
The 1890 purchasing guide names the face on printed page 348. Compare the
spiral P, double crossbar of A, long descending f and crossed g in the
Paragon setting. The smaller setting shortens several flourishes. The
decorated initials further down the page belong to a separate alphabet.

## Drawing

The native first patent sheet is a lossless extraction from the PDF.
The pen drawing in `banquet_ink.py` uses its own local origin at pixel
(687, 1310) on that image. Each image pixel corresponds to ten font units.
Hairlines follow the centres of the fine strokes. The heavier outlines
follow both edges of the shaded strokes. Curves restore breaks and irregular
pixel edges. The small angular shoulders of rounded letters are intentional.
The letter bodies supply the individual baselines. This removes the slope
across the rows while keeping the long descending strokes and low loops.
The windows in `tracing.json` refer to the native sheet and serve the
comparison proof. Splitting curves at their extrema keeps the TrueType
control box aligned with the CFF ink. The positioned paths are recorded in `companions.json`.

The complete advance of each capital accommodates its penwork. Contextual
kerning lets an overhang share space above short letters. The amount depends
on the widths available before the next tall character. This matters in
names such as *William*, where three narrow letters stand close together.
The original **th** is available with discretionary ligatures (`dlig`).
The apostrophe key shares the curved apostrophe drawing.

## Commercial alternatives

The other drawings come from the named specimens. The study grid for
these sorts has its baseline at 82 and the body of each small letter starts
near 42. The exact windows are in the extra glyphs of `tracing.json`.

- Stylistic set 1 (`ss01`) shortens the top strokes of A B D E F M N P R T V.
  The Chicago title shows F and T in *Type Foundry*. The second title shows
  D, E and R in *Brass Rules, Dashes, Etc.* The Paragon line on page 348
  supplies A, B, M and P. John Ryan’s page 90 supplies N and V in
  *National* and *Valuable*.
- Stylistic set 2 (`ss02`) supplies descending c, e and s. Compare *Etc.*
  on the second title, *Marder* and *List* on the first.
- The swash feature (`swsh`) gives t the long crossbar in *List*. Select
  it on the last t of a word. The joined th has priority when both features
  are on.

## Preparation

From the repository root, with the packages in `requirements-tracing.txt`
installed, run

```sh
python collection/banquet-1889/source/banquet_ink.py workspace/Banquet1889-Regular.otf
```

This builds the source OTF for import, including the positioning rules.
Normal builds read `font.ttx` and apply any individual glyph edits.
