# Caslon Series, Old Style No. 71

The 1896 collective specimen gives the two cases, small capitals, figures and
punctuation on printed page 82. The 10-point text and its stock lines set the
scale. The 12-point row supplies a clear Q and the 10-point synopsis on page
34 gives x in *Mexico*. The 1878 Eleventh Book calls the design Original Old
Style. Compare the ampersand in the Nonpareil paragraph and the arched join
in *collected* on page 88. The 1898 Desk Book identifies the face by name
and number on page 127.

## Registration

The native scans contain pale paper texture near several strokes. To
separate it from the ink, sample each grey crop on a finer grid before
thresholding. The filter widths and crop coordinates are in native pixels.
The fitted curves retain the advance of each existing character. The
10-point Q in the stock line has a clean bowl and an intact crossing
stroke. Compare the descending tail with the one in the separate small
capitals. The 6 and 8 rise above the lower figures in the same row.

## Small capitals

The short alphabet is printed below the full capitals between two sets of
figures. A through P come from the 10-point setting. Q and R follow the
9-point setting, where the curling tail and the leg of the R are separate.
The 8-point setting supplies S through Z except W, whose right diagonal is
broken there. Its complete 6-point impression retains the thin upstroke.
A typical flat sort is about 35 scan pixels high beside 57 for a full capital.
The tracing registers these forms near the 427-unit x-height and lets the J
and Q descend. Use `smcp` for lowercase and `c2sc` for capitals.

## Additional sorts

The 1898 Desk Book prints the long s (ſ, U+017F) and a row of special sorts
above the 6- and 8-point settings. The `dlig` feature offers ct, ſſ, ſb, ſh,
ſi, ſſi, ſk, ſl, ſſl and ſt. The two i forms each retain two pieces of ink.
Enter the long s explicitly where it is wanted. The same feature supplies
fi in *fine* and ff in *different* from page 82 and fl in *confluence*
from the 1878 setting. Default shaping preserves the separate letters.

The clearer 10-point q in *requires* on page 127 preserves the right
stem and the serif under the bowl. The original advance is unchanged.
The same setting supplies the apostrophe in *nature’s* and the semicolon
after *equal*. The colon follows *importance* in the 10-point text of 1896.
The 1878 ampersand comes from the abbreviation *&c.* after *corner*.

## Reproduction

Each entry in `tracing.json` identifies a page, a native pixel box and
the masks and metrics used for that sort. `reference/source-record.json`
identifies the source files and their checksums. To reproduce the complete
OpenType master before import, run the following from the repository root.

```sh
PYTHONPATH=scripts python collection/american-type-founders-company-caslon-old-style-1896/source/prepare.py --output workspace/Caslon-Regular.otf
```
