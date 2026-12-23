# Utopian 1887

William F. Capitain’s design patent D17,629 was issued on August 16, 1887
and assigned to Marder, Luse & Co. Page 53 of the 1889 Chicago specimen
prints the patent date with the name Utopian and shows a mortised letter.
Page 339 of the 1890 purchasing guide identifies the logotypes and the
ornaments supplied with each size.

## Letters

Use 100 steps for the body of the capital. In *Roving Tribes* the foot
of each capital runs well below the row of small letters. Place the latter
on a baseline 77 steps from the top, with the body of o about 54 steps
high. The figures sit on this same baseline except for the long tails of
3, 5 and 7. The teardrops of i and j are as high as the ascenders.
Compare the large *Fashionable* for the two weights of the stems, the
rounded turn of F and the long return on h.

The drawing gives the complete alphabets and figures. Restore interruptions
in the hairlines at a weight close to two steps. Draw each letter on its
own upright axis to remove the downward drift of the rows on the sheet.
The decorative pieces beyond Th are independent ornaments.

## Setting

Keep kerning on to fit short letters between projecting strokes. Without
kerning each glyph fits inside its own advance. The second form of A in
*Arkansas* leaves room for a small r. The same character has an n inside
it in *Annual*. The small letter remains ordinary text.

The 1889 impression of *Western* places the left edge of e about 393
image pixels from the start of a W that is 299 pixels tall. In *Exchange*,
x begins about 156 pixels into an E 302 pixels tall. The 1890 impression
of *Fashionable* gives an offset of 197 pixels against a capital height of
383. Use these measurements for the overlap, with extra clearance around
the finest tips.

- **ss01** selects the extended A, R and W. Try *Annual*, *Roving* and
  *Western*. Each is numbered 2 on the patent.
- **ss02** gives the plain double-bar A of *BANK* and the straight foot
  of T in *SEATING*. Both are on the 1889 page.
- **ss03** gives the pointed capital C of *Clubs* on that same page.
- **ss04** selects the second s, which dips below the lowercase baseline.
- **dlig** joins Ch and Th and substitutes the rising logotype for a
  separate lowercase *and*. See *The Chicago and Detroit Base Ball Clubs*
  on the 1890 page. Ordinary pairs such as Co in *County* use kerning.

## Preparation

The drawing file records the pen paths, native image windows and fitted
pairs. To prepare the OTF for import install `requirements-tracing.txt`
and run

```sh
python collection/utopian-1887/source/utopian_ink.py workspace/Utopian1887-Regular.otf
```

Normal builds use the editable master in `font.ttx`. The positioned
drawings in `companions.json` correspond to the windows in `tracing.json`.
