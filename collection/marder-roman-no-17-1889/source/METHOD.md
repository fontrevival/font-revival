# Marder Roman No. 17 1889

The complete original Bourgeois capital and figure rows on printed p. 17 are the selected source. Original upright mixed-case settings on that same page supply every lowercase sort. For example, judgment supplies j, qualification supplies q, expands supplies x and Gazing supplies z. Four slight serif contacts in the capital line are split at the original letter boundaries. The photographed cap V is lightly compensated to preserve its weak right hairline. Long Primer Roman No. 17 on p. 18 supplies the zero, scaled against the original figured row. Use source/prepare.py to reproduce the outlines using tracing.json.

## Capital Q

Bourgeois Roman No. 17, printed page 17. The terminal continues through row 2675. The new lower limit leaves four blank rows. Two small exclusions separate the shoulder from the adjacent P. Retain the original vertical scale, cap alignment and sidebearings. The measurements use the full native page with the origin at the top left. The end of the tail curves upward to the right.

## Letters and alignment

In the Bourgeois setting, compare “occasional”, “his”, “working”, “specimens”, “divides”, “when”, “Western” and “His” with the short alphabet. The diagonal between the two halves of W breaks in the alphabet. It survives in “Western”. The same problem occurs in the lowercase w. Use the lighter scan of “when” in the New York Public Library copy. The second d of “added” in the 1890 guide on page 190 gives the whole bowl. The file `tracing.json` records the source boxes, exclusions and scale for each letter. All coordinates start at the top left of the named image.

In the 1889 capital row, the top edge of A, B, D, F, H and I falls at pixel 2605. The tops of U, V and W fall at 2607, X at 2608 and Y and Z at 2609. At the scale of 686 units for the 57-pixel cap height, raise these last six letters by 24, 24, 24, 36, 48 and 48 units respectively. Preserve their advances, the slight overshoot of the pointed letters and the original loop of Q.

## Figure styles

The Nonpareil rows on page 13 of the 1889 specimen and the Agate and Nonpareil rows on pages 182 and 183 of the 1890 guide show two separately named series. The Skeleton set has narrow strokes with simple ends. The Three-fifths set has a wider face with serifs. The Agate setting on page 182 of the guide preserves the diagonal of 4, the neck of 5 and the upper stroke of 6. Use the clearer Nonpareil 9 on page 183, separating the two neighbouring digits. Compare the punched openings in both dollar signs with the one in Long Primer Roman No. 17 on page 191. Reconstruct narrow openings where ink has spread between the stems and strokes. The numeral crops retain each figure’s proportions.

The regular figures keep their original advances. The Skeleton figures in ss01 use a half-em advance chosen for columns. The Three-fifths set in ss02 uses three fifths of an em. Each set includes the corresponding dollar sign. Use one set at a time. After building the fonts, run `python source/figure_proof.py` in the family directory to reproduce the side-by-side proof from the OpenType substitutions.
