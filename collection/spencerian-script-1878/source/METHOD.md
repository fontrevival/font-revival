# Spencerian Script 1878

Richard Smith’s United States design patent D10,673, dated May 7, 1878,
shows both alphabets and the figures. The description singles out the
right strokes of H and N, the low arm on K and the waved terminal and
open dot on V. Those details identify the hand across the specimen books.

## Reading the printed settings

The large setting on printed page 42 of the 1892 Philadelphia book
supplies the slope and most of the small letters. Compare *Coaching
Club*, *Philadelphia* and *Hornblowing*. Pages 40 and 41 supply the
commercial signs, the two-stroke hyphen in *wave-like*, the long s
in *Addreſs* and the complete row of figures. The long s has its own
code point. Type it explicitly for historical spelling.

*United* on page 46 supplies U. The separate narrow hand called
Spencerian Script No. 2 and the ornamented initials appear alongside
the ordinary script in the trade books. This alphabet follows the
wider hand throughout.

- The Cincinnati 1882 setting on page 63 shows *Youthful Vacation*.
  Its Y and V retain the fine return strokes.
- The 1885 Philadelphia book shows B, E, K and W on page 55 and
  the descending loop of J on page 56.
- *International* and *Loaning* on page 209 of the American Type
  Founders Company book give large impressions of I and L.
- The patent supplies Q, X, Z and lowercase z. The fine strokes
  of X and Z break in the one-bit image. The curves join the visible
  ends. Lowercase z follows y just before the figures.

The boxes in `tracing.json` refer to the supplied images before the
recorded counterclockwise turn. They retain adjacent strokes where the
type is joined. The word or row is identified with each box. The four
1892 images retain the original camera samples turned upright in the
book. The large settings run across the page.

## Drawing and spacing

The pen study uses a body height of 100 divisions. Each division maps
to four font units. In *Philadelphia*, the writing leans approximately
84 divisions to the right over a rise of 100. The lowercase measurements
remove that slope. The pen paths restore it before stroking, so the
hairlines retain their weight around curves. The capitals and figures
are drawn at their printed angle. The baselines follow the letter
bodies. The loops and the ends of descending strokes are free to vary.

A rising connecting stroke meets the next letter at height 42. The
ordinary C, L, V, Y and Z use this join too. Overlapping round ends
keep the line continuous across the sidebearings. The kerning in
`features.fea` leaves the connecting pairs fixed and allows room for
the flourishes, including those that reach across a narrow letter.
Keep kerning on and tracking at zero when setting words. The figures
have equal advances. The higher tops of 6 and 8 and the raised turns
of r and s are intentional. Their measured limits are in `sizing.json`.

## Optional forms

- `dlig` joins th under one crossbar, as in *the* on page 41.
- `ss01` turns C back into its counter, as in *Club* on page 42.
- `ss02` loops the final t as in *at* on page 42.
- `swsh` extends the foot of the final t as in *acquirement* on
  page 41 and adds the sweep around the full stop in *Drive.* on
  page 42. Select one ending for t at a time.

## Preparation

From the repository root with the tracing requirements installed, run

```sh
python collection/spencerian-script-1878/source/spencerian_ink.py --output workspace/SpencerianScript1878-Regular.otf
```

The pen program reads the positioning and substitution rules from
`features.fea`. The positioned outlines are also in `companions.json`.
The regular build uses the imported `font.ttx` master.
