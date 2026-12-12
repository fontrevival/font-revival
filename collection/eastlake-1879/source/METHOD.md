# Eastlake source preparation

The American Type Founders Collective Specimen p. 298 names MacKellar, Smiths & Jordan as the original foundry. Its clear 36- and 24-point settings supply most of the capitals, including Z in ZEPHYRS. The same series verifies the original figures and lower body capitals with the same hairline and angular details. The Pacific Coast Blue Book supplies J and K. Ryan p. 99 supplies C, Q, V, X and the selected Brevier figure stock. Original body sizes register at one scalable cap height. The reference copies retain the original pixel data.

The Klingspor Museum designer inventory attributes Eastlake to William W. Jackson in 1879. [Designer inventory](https://www.klingspor-museum.de/KlingsporKuenstler/Schriftdesigner/Jackson/WJackson.pdf)

`PYTHONPATH=scripts python scripts/trace_specimen.py eastlake-1879 --output workspace/Eastlake1879-Regular.otf`

## Ampersand

Palmer & Rey set CROSSCUT & BROADAXE in Two-Line Pica and GORDON & GOTCH
in Two-Line Great Primer. Both lines appear on PDF page 119 of the 1884
book and on printed page 114 of the 1887 book. Both impressions show an
open hook on the right, two loops and a straight foot. The larger 1887
setting retains the fine tip of the hook and a level baseline. Its two
round capitals alongside the ampersand are about 173 pixels high.

The crop in the tracing file uses the unchanged 1887 scan before its
quarter turn. The corresponding box on the 1884 scan is
[3708, 1788, 3907, 1917], turned 270 degrees counterclockwise for inspection.
Set the loops at the cap line with a small round overshoot. The side
bearings follow the capital O.
