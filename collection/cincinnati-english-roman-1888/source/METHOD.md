# Cincinnati English Roman 1888

The English No. 2 and Three-Line Nonpareil No. 4 settings share the loop in the Q, the inward turn of R and the proportions of the narrow capitals. The figures run from 1 to 5 at the left and 6 to 0 at the right of each lowercase row. The alphabet between the capital and lowercase lines supplies the actual small capitals, including J. OpenType smcp and c2sc use these separately printed forms.

The English setting gives clearer joins in M, N and W, the crossbar of 4 and both counters in small B. Its question mark has a distinct dot. The larger setting supplies the other drawings. Its opening Quousque provides a clear loop inside the tail of Q. The lowercase c comes from nocturnum, where the terminal stays attached. The paired f comes from effrenata and the æ from præsidium.

Both source files preserve the native 4030 by 6460 image of page 17. Two binary encodings survive. The lighter Google image preserves the gaps between the serifs on several letters. Each inventory entry identifies the chosen file by its index in font.json. The crop coordinates start at the upper left of that file. The small tilt correction follows the median slope across the chart. Each regular letter, small capital and ligature has its own crop in tracing.json.

An isolated dot of i beside j is excluded. Narrow masks reopen touching serif ends in h, the joined ff and small capitals A, H, W and X. The small W uses a higher cutoff to retain the faint interior diagonal between two surviving sections. The Q tail and lowercase descenders extend below the line. The figures have equal advances. All spacing is editorial.

To reproduce the master from the native page images, run source/prepare.py with the repository scripts directory on PYTHONPATH, --output pointing to a temporary OTF and --potrace pointing to Potrace 1.16. The regular build uses the checked source/font.ttx.
