# Source and preparation

The Boston Type Foundry's 1889 printing material list shows title-case abbreviations for the twelve months. Printed page 48 shows the pieces alongside dates in sample address columns. The independent impression retained from the 1892 Central and Boston catalogue supplies clearer letter detail. The 1892 leaf credits the Central Type Foundry.

The stock headings describe the original metal bodies. The inventory links the repeat sizes and records individual witnesses. The same month design has a single scalable outline in each style.

The source register gives native pixel boxes, scan hashes, and the selected witness for each drawing. The prepared source PNGs correct paper brightness. Dated settings on the 1889 page supply the clearer F and visible cap strokes in Feb, Mar, May, and Nov. The recorded regions recover the narrow hairlines between visible endpoints and clarify openings obscured by ink spread. The stored masks and the accompanying method reproduce those repairs. The width preserves the printed proportions, with a common cap and baseline scale shared by each style. For Aug and Sep in Narrow Sans Em, local thresholds recover the whitespace between the printed letters. The two early impressions confirm the spacing at those boundaries.

Use `python source/reproduce_mailer.py` from the family directory to verify crop pixels against the retained pages. With Potrace 1.16 available, pass `--output path/to/master.otf` to recreate the initial master. The collection's regular build uses `source/font.ttx`.
