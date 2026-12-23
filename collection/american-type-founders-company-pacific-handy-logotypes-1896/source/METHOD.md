# Handy Logotypes

The 1896 San Francisco catalogue prints four groups on two pages. Source coordinates use the native JPEG 2000 scans. The inventory gives each printed stock number, including 619 as printed on page 552. Repeats are linked across the two plates and to earlier Boston, Ryan and Philadelphia impressions. Page 553 sets the folded ribbon No. 553 at a quarter turn to No. 544.

The trace retains the drawn and engraved lines in a single ink. Source-relative exclusion rectangles remove fragments of adjacent prices and lettering. Private Use assignments distinguish the designs when used as a font.

The shaded logotypes use a local ink cutoff to retain the closely spaced hatch lines and fine counters visible in the scan. Their multi-tone companions trace three ink-density bands from the original impression and share the same native frame. The individual tracing entries specify the threshold window and limits.

## Palmer & Rey comparisons

Open the interior letterforms and restore the contours in two Office of and two Of the billhead ornaments. Compare the lettering with the original page of Handy Logotypes in Palmer & Rey’s 1887 specimen, printed p. 240. Compare the repeated marks within that page and use the straight edges of the group price frames where they show a consistent tilt. Retain the calligraphic slope. Separate fine ink from the surrounding paper by local threshold and fit each mark proportionally within its earlier bounds.

The comparison inventory in `palmer-rey-1887-comparisons.json` gives the previous recipe and the selected impression for each revised drawing. Earlier assignments and advances stay in place. Native coordinates precede the page turn. The tracing recipe includes any additional turn used to retain the catalogue orientation.

## Bought of

The Chicago guide of 1890 repeats these designs at larger ink
weights. Compare the ends and junctions in both impressions.
Retain the finer lettering and shading in the original source.
Use local thresholds to recover the thin strokes and bridge the
remaining interruptions at the width of their surviving ends.
The precise widths of these connections are estimates.

The inventory in `chicago-logotypes.json` gives the earlier recipe
and the Chicago comparison windows in native pixels. For each
single-ink correction, use the revised recipe in `tracing.json`.
After cleaning, clear the small rectangles under `paper` and draw
the polylines in `ink_paths`. Each line starts with the width in
pixels followed by alternating x and y coordinates from the top
left of the crop before the four-pixel tracing margin. Use round
joins. Trace this mask in the original frame. The three tonal bands
continue to use the unmodified scan. The final single-ink outlines
are in `source/glyphs`.
