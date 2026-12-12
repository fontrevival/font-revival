# Palmer and Rey Scotch Roman No. 17 1884

The two No. 17 settings on the Scotch Romans sheet in the 1884 book give a Pica paragraph, two rows of capitals at each size, figures and currency signs. Compare the tail of Q, the leg of R and the top of M with the Pica line of Series 10 on page 39 of the 1887 specimen. These impressions supply the same design under two different numbering systems.

Set the 48-pixel Pica capital line at 700 units. The ordinary lowercase reaches about 30 pixels, with some variation at the arches. The Small Pica words *injury*, *quality* and *extra-hard* supply j, q and x. Scale their 26-pixel x-height to 432 units. Take the ampersand from the Small Pica capital line. Three punctuation marks come from the Long Primer No. 17 paragraph on the preceding leaf. Retain the figures on a common advance. The small capitals are separate drawings. Enable smcp for lowercase and c2sc for the capitals.

Use the native rectangles in inventory.json with the original colour scans. Threshold polygons use native crop coordinates. The rotation in tracing.json is counterclockwise, applied after cropping. Turn PDF page 22 of the 1884 book through 90 degrees. Turn PDF pages 21 of 1884 and 49 of 1887 through 270 degrees. On j, clear the edge of the adjacent n. Use local thresholds at the thin crowns of Q and 9 and the light arch of small capital G. Keep the two openings of each Q and the double stroke of the dollar sign.

From the repository root, run the following with the production dependencies available.

    PYTHONPATH=scripts python collection/palmer-rey-scotch-roman-no-17-1884/source/prepare.py --output /tmp/scotch-roman.otf --potrace potrace

This assembles the traced drawings and the substitutions from features.fea. The editable production master is source/font.ttx.
