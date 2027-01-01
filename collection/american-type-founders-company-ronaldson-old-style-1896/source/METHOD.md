# Ronaldson Old Style

The New York specimen calls the face Old Style No. 72. In the 1892 Compact
Book, compare the biography of James Ronaldson under Old Style No. 4 on
printed page 93 and No. 8 on page 113. The setting continues from capital
J and small capitals to the alphabet, figures and the verse beginning
*Twice I received a wholesome castigation*. Page 100 of the 1897 specimen
has the corresponding text. The swept Q, flared T, descending J, steep
headed ascenders and ct in *prospects* identify the same type.

## Registration

Use the 12-point alphabet on page 113, with the unbroken outer curve of O
and lower sweep of C from the Pica alphabet on page 93. The top of the
capital line runs downhill to the right. A fit to the feet of the flat
sorts gives a correction of 0.7352 degrees counterclockwise on page 113.
The inclination varies down the page. Each crop records its own line
correction. The fine rising stroke inside W is visible on the original
and survives the grey threshold. The m in *whom* and n in *approbation*
keep their feet separate.

The 1896 collective specimen gives x and z in *Mexico* and *Mendoza* on
page 37, and j in *subject* on page 86. Its page 87 supplies the colon
after *importance*. The clearer 18-point Pacific Coast figures on page
191 retain the widths of the original revival. Their tops and descenders
follow the printed row, including the high 6 and 8.

The ampersand and double quotation marks come from the Long Primer account
of Binny & Ronaldson on printed page 99a of the 1885 Eleventh Book. The
exclamation point follows *brother* on page 96a in 1897. The dollar has
two sloping strokes as printed on the Philadelphia Horse Show season
ticket on page 488 of the 1900 Desk Book.

## Optional settings

Use `smcp` on lowercase or `c2sc` on capitals to select the separately
cut small capitals. The principal source is the complete small alphabet
below the 10-point setting on page 87 of the collective specimen. M and N
come from the 11-point line, where their thin left stems are intact.

The `dlig` substitutions are ct, fi, ff, fl and ffi. The first two come
from *prospects* and *fire* on page 113 in 1892. The other three are in
*suffrages*, *influenced* and *office* in the 8-point solid paragraph on
page 48 of the 1904 Government Printing Office book. The thin bars in the three government
ligatures and the four counters in the dollar sign print unevenly.
The curves in `fine-strokes.json` follow the individual strokes and
retain the open spaces. The original letters remain separate by default.

## Accented stock

Page 55 of the 1904 specimen prints the full capitals and small capitals
side by side. The lowercase follows on its own line. The 12-point setting
supplies most accents. The full capital Í comes from the 8-point line.
The small capitals Í and Ó appear at 10 point. Only the small Ó is attested,
so lowercase ó can take the small capital feature but the ordinary capital
Ó remains outside the character set.

Each accented entry gives the whole sort in `box` and the mark in
`mark_box`. Apply the mark at the recorded size, height and offset to the
registered base. The accented i uses the body of i without the dot.
Apply the same advance to a base and all its accented forms.

## Superiors and inferiors

Page 52 prints two complete 11-point cases of miniature letters and figures.
Select them with `sups` or `subs`. The lowercase bodies measure about 16
scan pixels high. Correct the angle of the two settings independently by
fitting the baseline to letters without descenders. Align corresponding
impressions and use the pair to place each stem, bowl and serif. Curves
were fitted by hand where a single threshold would break the thin strokes
or close the counters. Some fine edges are approximate at this scale.
The miniature letters and old-style figures share a digital baseline
in each position. The letter rows give a separation of about 29 scan
pixels, or 487 font units. Align the figures to the corresponding
letters so that mixed settings keep their line.

`superiors-and-inferiors.json` holds the source boxes, measured line
angles, digital baselines and 36 editable pen drawings in font units.
Translate each drawing into its two positions. The cuts retain their own
widths and proportions. The numbers have a common advance.

## Reproduction

Page locations, rights and image hashes are in `reference/source-record.json`.
The 1892 references preserve the native grey levels after a quarter turn.
In `tracing.json` the native boxes have exclusive right and lower edges.
Interpolate the grey samples before rotation and thresholding. Use the
listed sidebearings and widths. The TrueType build keeps the master
origins, including the small capital I and its acute form. Run the following from the repository root
with the project dependencies installed.

```sh
PYTHONPATH=scripts python collection/american-type-founders-company-ronaldson-old-style-1896/source/prepare.py --output workspace/Ronaldson-Regular.otf
```
