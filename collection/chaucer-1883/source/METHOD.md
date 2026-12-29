# Chaucer

Herman Ihlenburg’s [design patent](../reference/D013950.pdf) was granted
on May 29, 1883 and assigned to MacKellar, Smiths & Jordan of Philadelphia.
The name Chaucer appears in the books. The specification describes the
lighter coils at the ends of strokes and calls out the unequal points
of W and the plain ends of M and U. The drawing also matches the two
forms of S and the five joined pairs in the setting of the type.

## Using the alternate letters

| OpenType feature | Setting | Example |
| --- | --- | --- |
| `liga` | The shared stroke of th and the i beneath the rising bar of t. Enabled by default. | the, Antique |
| `dlig` | The returning s beneath i, the slanting stroke above nd and the loop of g under n. | Discovery, Islands, Winged |
| `ss01` | A pointed S, curled d and k, angular r, long s, footed t and short y. | Ship, Proceed, think, Port |
| `ss02` | Descending h, m and n. | Spanish, made, Captain |
| `salt` | Both groups of alternate letters. | Captain Jack |
| `swsh` | Long rules on T, F and d, and a long foot on t. | To Captain Jack Tar, Antique Furniture, made, Winged, and half, Port |

The last five features are optional. The joined pairs take precedence
over individual alternates. For instance, turn off `dlig` to use the
long level rule in “and half” instead of the sloping rule over nd.

The swashes need room. T extends before “o ” or “ar”. F extends between
“e ” and “ur”. The top of d extends after “ma” or “ge” and both its head
and foot extend after “an” before a space. The foot of t extends after r.
These choices reproduce situations in the printed pages. A word space
is part of the context for some substitutions. Applications that shape
one word at a time may omit the corresponding rule.

## Identifying the types

The 23 readings in [settings.json](settings.json) cover seven editions,
including two headings. Each edition has its own list of absent letters
and figures. The 12, 18 and 24 point settings inform a single design.

- MacKellar, Smiths & Jordan, 1885, pages 62c and 62e. “Leather”
  gives L. The invitation supplies 3 and 9, and “think” has a curled k.
  The heading “Circular Black” on 62e is set in Chaucer. A different
  shaded face carries the Chaucer heading on 62c. The date in the invitation belongs to the example.
- MacKellar, Smiths & Jordan, 1892, page 58. “Antique” gives q.
  The date, the rule after it and the punctuation in the passage
  supply figures and marks. The branches around the Captain Jack
  setting are separate ornaments.
- John Ryan Foundry, 1894, page 213. The T of “Thinkwell” has the
  returned stroke of “Tree”. Compare it with the pointed S of “Ship”.
  The angular r in “Bremen” and “Port” also appears in the patent.
  The z in “Switzerland” curls inward at its upper left.
- American Type Founders Company, 1896, page 276. The large type of
  the Marlinespike story supplies most of the ordinary letters. Compare
  the high peak of s and the different rules above “made”, “Winged” and
  “and”. The 18 point setting shows the shorter y and the angular r.
- American Type Founders Company, New York, 1897, page 70 and
  Handy Specimen Book, 1897, page 300. The parallel settings help
  distinguish the short and descending letters.
- American Type Founders Company, A Desk Book of Printing Types,
  1898, page 560. The light impression separates the tips of C.
  “To” shows the joint between the T and a straight rule. “Switzerland”
  gives the z and the slanting nd. The January notice supplies 5 and U.

Together the books leave **K Q V X Y Z j 4 7** unrepresented in ordinary
text. The signed [plate](../reference/D013950-000.png) supplies all nine.
It is small and some fine lines break up, particularly the return of j.
The new curves follow the visible turns and the change of weight in the
larger scrolls. Straight extensions follow the lengths of the added rules.

## Drawing and measurement

[tracing.json](tracing.json) gives the main image window for each drawing.
Some windows also contain parts of neighbours or of the shorter letters
beneath a rule. The measurement records give the slope of each printed
line and the baseline at the left of the window. Removing the local slope
keeps the page skew out of the type while preserving the angled strokes.

The coordinates in [chaucer.py](chaucer.py) run downwards from the capital
line at zero to the baseline at 200. Short letters start near 88. The peak
of s reaches 48. The master reverses the vertical axis and scales both axes
by six. The side bearings, pair adjustments and choice of substitutions
are editorial. The path data also appear in [companions.json](companions.json).

The canonical master is `font.ttx`. Recreate the OTF input from the
repository root with the project environment.

```sh
python collection/chaucer-1883/source/chaucer.py --output Chaucer.otf
```
