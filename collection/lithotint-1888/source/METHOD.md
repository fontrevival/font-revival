# Lithotint 1888

William F. Capitain’s design patent D18,613 was issued on September 18,
1888 and assigned to Marder, Luse & Co. The original plate shows the whole
alphabet, figures, punctuation, alternate letters and logotypes. It supplies
J, Q, X, Z, j, q and z. The two appearances of the dollar sign agree.

## Reading the print

The 1889 Chicago abridgement shows *Railroad Company* on page 58. Page
343 of the 1890 guide gives *National Bank* and the large NEVADA. In the
1894 Ryan specimen, page 85, compare the two p impressions in *Supplied*
with *Company*. The Ryan page also shows the projecting bar of Th.
The Pacific Coast Blue Book of 1896 has the 36 point *Natures House* and
*DOMESTIC* on page 502. The collective specimen of that year gives the
full line of figures, the descending e in *Foreign*, and an ampersand in
*OFFICERS & PRIVATES* on page 474. Rotate that last sample eight degrees
counterclockwise to level the tint.

## Drawing

Measure the depth of a capital from its top to the foot of the face.
Take 100 steps for that distance, or 700 font units. The face measures
about 209 pixels in the large Pacific and collective settings. Their
horizontal rules are a little over six pixels apart. Keep 34 rules per
capital and a white margin between the ruling and the outline. Carry the
edge down and to the right by 4.8 steps to form the shade. Split curves
where the diagonal touches them to keep the tips connected.

The fall of the lowercase is deliberate. In *Fashionable* compare the
tails of h, n and e with the short a. The pointed c and the last leg of
m also run low. Keep the high stroke on u, v, w and y. Figures follow the
line after the dollar sign in the collective specimen, with 2, 3, 5, 7
and 9 dipping below their neighbours.

## Setting

Kerning draws letters into the open corners around A, F, L, P, T, V,
W and Y. The figures keep their individual advances in every combination.

- **ss01** gives the small capital form of e seen in *Natures*.
- **ss02** selects the short n of *National Bank*.
- **ss03** selects the long s of *Flowers*.
- **dlig** sets Co, Ch and Th from the three logotypes on the plate.
  The tail of C passes underneath the following letter, and the arm
  of T passes behind the h.

## Preparation

Install `requirements-tracing.txt` and run the drawing program to prepare
the OTF for import.

```sh
python collection/lithotint-1888/source/lithotint_ink.py workspace/Lithotint1888-Regular.otf
```

Regular builds use `font.ttx`. The source windows in `tracing.json` are
in native pixels before rotation. The positioned paths are recorded in
`companions.json`.

## Rendering the tint

The web fonts carry the same CFF outlines as the OpenType version.
In TrueType the long horizontal sides of the engraving are divided
into short collinear segments. Their positions, widths and separation
stay the same. The additional points help keep the lines distinct in
renderers that apply automatic hinting. Compare the fine rules inside
O, B and the figures at several sizes.
