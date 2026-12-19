# Palmer and Rey Condensed Concave 1887

Palmer & Rey gave this face two names. Their 1884 specimen calls it Condensed Concave. Their 1887 book sets its nine bodies under Concave Condensed on printed page 66. The same pointed shoulders, narrow bowls and diamond crossbars recur in both books. Compare the R in PRISMATIC with the earlier R in NORCROSS.

The largest settings on page 66 supply 21 capitals. The narrow Q in the 1890 Marder, Luse & Co. setting of LIFE QUARREL has a curled foot. Compare the Q in QUESTIONS on page 358* of MacKellar, Smiths & Jordan. The Marder impression has a clearer tail and larger counter. The Z comes from GAZE in the 1889 Marder specimen. The consecutive figures come from the 18-point setting in the American Type Founders Company specimen on page 187. A single native crop contains the words INSTRUCTIONS IN CALISTHENICS and the full figure line below.

The ampersand appears between MORNINGWALK and CHEERFULFACE. The apostrophe is in BROKER’S on the 1884 Palmer & Rey sheet. That sheet supplies the separate stem and dot after NEW DEAL. Both apostrophe encodings use one drawing.

## Measurements

Each rectangle in `tracing.json` is in pixels of its reference image before rotation. Rotate the two Palmer & Rey crops by the quarter turns recorded there. Measure the remaining line angle from the centres of the ink bounds, omitting punctuation, ornaments and the descending Q. The median slope of pairs more than 35 percent of the row window apart gives each line correction. The measured corners rotate the crop about its centre without changing its scale. On the 1887 sheet the angle falls from 0.896 degrees in JOY to 0.728 degrees in PRISMATIC.

Scale each drawing in proportion to its ink height. Straight capitals stand 700 units tall. Curves slightly overhang the line. The Q extends 140 units below the baseline. The ten figures have equal advances. Pair adjustments bring together capitals whose sloping contours leave a wide space between them. The reference coordinates, settings and positions are in `inventory.json`.

To reproduce the traced master from the collection root, run the command below with the tracing dependencies available.

    python scripts/trace_specimen.py palmer-rey-condensed-concave-1887 --output /tmp/condensed-concave.otf

The editable master is `source/font.ttx`.
