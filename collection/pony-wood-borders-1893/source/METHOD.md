# Measured repeats

The original strips were printed in extended lengths. Their inventory records the measured pitch and a registered central cut. The reusable outlines preserve a complete period and use the corresponding width as the advance. The detached rails are squared within their measured bands. The first and last pixels at each repeating edge share the observed boundary profile. The star motifs remain inside their measured ground and rails.

Numbers 20 and 24 provide other dimensions of the two-rail star rule. Number 23 is an additional dimension of the lower-rail pattern. Each composition has one canonical drawing. The source separately advertises solid corner pieces without showing them on these plates.

The CFF master and the revised outlines can be retraced from the supplied original images using source/derive.py and the shared Potrace workflow.

The two plain wood rules use the central 72 native pixels of the strongest W and J impressions. The repeated strips are squared to the observed rail bands and preserve their measured spacing. R and U in the two-rail pattern, and E and H in the three-rail pattern, provide additional historic body evidence. The source inventory records all six profiles and the comparison with earlier staged rule designs.

## Palmer & Rey comparisons

Recover the forks, round dot and crossed band on Wood Borders Nos. 49, 84 and 40. Palmer & Rey’s 1887 San Francisco specimen shows these three numbered patterns around Holly Wood Type on archive leaves 292, 293 and 294. Each larger interval has at least twice as many horizontal samples as the corresponding strip on Pony page 398. Compare the adjacent repeats and the four arms of the frame. Use one period with matching edge profiles. Turn each side to the top, square the measured quadrilateral, and set the two detached rails to their continuous printed bands. Each period fills its established 600-unit-high cell and retains both edges at the former advance.

The comparison inventory in `palmer-rey-1887-comparisons.json` gives the previous recipe and the selected impression for each revised drawing. Earlier assignments and advances stay in place. Native coordinates precede the page turn. The tracing recipe includes any additional turn used to retain the catalogue orientation.

## The Chicago wood rules

Compare the one-rail Pony No. 25 with the seven stars in Chicago
No. 23 and the two-rail No. 26 with the seven in No. 24. The larger
Chicago impressions separate the points from the soft corners
between them. In each row, align the stars by their centres of
area and take the mean of the seven light openings. A pixel above
144 on the grey scale counts as light. Match the mean to the
Pony opening by rotation, translation and uniform scale. The
different numbered sizes retain their original spacings in the
inventory. No. 22 has another impression of the two-rail pattern
with a shallower central band.

In Border No. 47, compare the sides of the dark block and the
short necks at its top and foot. The Chicago dot occupies 52 by
54 pixels. The smaller Pony print has a flat spot at the bottom.
Set the dot to the mean diameter of the round impressions within
the existing cell. Keep the shoulders slightly rounded. Level the
rules and match the ink at the two edges of the character.

Measurements in wood-comparisons.json start at the upper left of
the specified image or crop, with y down. Star centres are page
coordinates in the Chicago scan. Rail levels use Pony crop pixels.
The opening measurements give x, y, width, height and area. The
tracing recipe and derive.py retain the initial shapes. The three
fitted drawings in glyphs/ take precedence during a family build.
