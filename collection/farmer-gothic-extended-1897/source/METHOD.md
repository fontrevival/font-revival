# Farmer Gothic Extended 1897

## Cabinet 12

The United States Government Printing Office printed these
capitals on page 45 of its 1897 Job Division specimen.
The archive metadata gives 89. The number at the foot
of the page is 45.

Cases 29 through 32 in cabinet 12 carry the heading Gothic
Extended. Below each case number the printer gives the initials
A D F followed by a dash and a 6. I attribute the series to
A. D. Farmer & Son. The book spells out the firm's name in a
Roman heading on [page 1](https://archive.org/details/specimensofjobdi00unit/page/n11/mode/1up).
The date in the family name is the date of the book.

## One alphabet

I used the twelve-point capitals in case 32 from A through
Y. The Z comes from case 31 immediately above. The six-
and eight-point settings show the whole alphabet and all
ten figures. Compare the Q in these two lines. At six points
its tail runs down to the right. In the larger sizes it
curves back up. I kept that upturn, the small enclosed loop
inside the bowl and the arch on the leg of R. The two
five-point settings have their own numbers.

The cap height is 700. The gap between the left and right
stems of H is 496. Round capitals overshoot by six units.
In case 32 the figures occupy a line of their own. The 1
is a simple upright and the crossbar of 4 extends well to
the right. I used proportional advances with the narrowest
at 430 and the widest at 930. The words on the proofs are
examples of the resulting spacing.

The curves are in extended.json. The selected line, body and
crop for each drawn sort are in inventory.json. Character indices
start at zero and omit spaces. Subtract drawing_offset_x from
the final x coordinate before applying the two rows of
drawing_to_image to (x, y, 1). The result is a point on the
upright source page in pixels measured from the top left.

To assemble the import font from the project root run

    PYTHONPATH=scripts python collection/farmer-gothic-extended-1897/source/prepare.py --output GothicExtended.otf

Standard builds use font.ttx.
