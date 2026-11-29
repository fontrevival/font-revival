# Boston Expanded Roman 1889

The lettering is printed in the wood-type stock table on p. 27 of the Boston
Type Foundry’s 1889 specimen (archive leaf 33). The descriptive family name
refers to the printed design. The table does not identify its designer or
specify the material of the sorts used to set the text. The native JP2 and
its acquisition record are in `reference/`.

The table repeats both alphabets in three columns. A separate row contains all
ten figures and a two-stroke dollar sign. The punctuation, ampersand and five
f ligatures also appear as individual sorts. The two angled strokes serve as a
hyphen in the page’s display headings. They map to U+2E17 and ASCII hyphen.
An ASCII apostrophe aliases the printed apostrophe. The historical f ligatures
are also available through the default OpenType ligature feature.

`selection.json` records the repeated crops and the chosen impressions.
`tracing.json` gives the exact native coordinates and local thresholds.
Bicubic interpolation at four times the native sampling rate lets Potrace
fit the boundaries of the small prints. Several fine cross strokes required
a lighter threshold or a clearer impression from a different column. The
same scale applies to both axes. Registration and bearings are digital choices
since the stock table gives no spacing between adjacent sorts. The tall
pointed serifs and the shallow but broad lowercase remain visible.

Prepare the master with the pinned Python environment and Potrace 1.16.

```sh
python collection/boston-expanded-roman-1889/source/prepare.py --output workspace/BostonExpandedRoman1889-Regular.otf
python scripts/fontrevival.py import boston-expanded-roman-1889 workspace/BostonExpandedRoman1889-Regular.otf
python scripts/fontrevival.py build boston-expanded-roman-1889
```

The normal build uses the committed cubic master. The comparison PDF pairs
each drawing with its impression in the table. The proof profile fits
the broadest drawings within their individual PDF cells.
