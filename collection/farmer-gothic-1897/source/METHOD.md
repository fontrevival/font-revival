# Farmer Gothic 1897

## The printed cases

The United States Government Printing Office lists the supplier
as A D F in the left margin on page 44. Compare the name of
A. D. Farmer & Son above the Roman on
[page 1](https://archive.org/details/specimensofjobdi00unit/page/n11/mode/1up).
The page indexed as 87 in the archive has 44 printed at its foot.
The inventory retains the number of each Gothic on this page.

The 5-point No. 3 and 6-point No. 4 both show every letter
and figure. The 8-point and 10-point sizes are No. 3, the 12,
18, 36 and 48 are No. 1 and the 24 is No. 2. The letters vary
across these sizes. In particular the 12-point Q has a loop
inside the bowl. The larger 18-point Q carries a shallow
curved tail below it. I used the latter.

## Drawing from the alphabets

The bottom line shows ABCD and abcdef. In b and d the bowls
come down to a very fine stroke where they meet the stems.
The 36-point line shows a similar join at the top of h. Its G
ends with a short upright. Compare the horizontal bar in the
18-point G a little above. The 24-point line shows the splayed
arms of K and the sharp central point of M.

I took each letter from the largest setting on the page
that prints it. The 18-point line runs out at V in capitals
and reaches z in lowercase. WXYZ come from the 12-point
setting. For the figures compare the complete 6-point line
with the 18-point setting below COAL AND WOOD on page 159
of John Ryan’s 1894 book. The latter is Gothic No. 4,
stock No. 1659. It shares 23 different letters with the
18-point line here, including the same broad w, tall t and
narrow, closely joined a. The figures are three times as
high in the scan. I drew 2 through 0 from that setting.
The short flag on 1 is particularly clear at 36 points
in the government specimen. The figures have a common advance. All the samples in words
are editorial.

The matrices in inventory.json map the drawings to the
photograph after the left bearing adjustment is removed.
The slope was measured for each line. Character offsets
in the settings ignore spaces and count from zero.

To assemble the import font from the repository root run

    PYTHONPATH=scripts python collection/farmer-gothic-1897/source/prepare.py --output FarmerGothic.otf

Standard builds use font.ttx.
