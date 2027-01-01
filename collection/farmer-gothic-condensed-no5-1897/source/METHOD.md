# Farmer Gothic Condensed No. 5 1897

## The case marks

The United States Government Printing Office printed Gothic
Condensed No. 5 three times on page 47 of its Job Division
specimen in 1897. The numbers at the left are 14–15, 16–15 and
18–15. Beneath each pair are the initials A D F followed by 5.
I have attributed the face to A. D. Farmer & Son. The printer
spells out the name above a Roman setting on
[page 1](https://archive.org/details/specimensofjobdi00unit/page/n11/mode/1up).
The archive index labels the Gothic page 93. The number printed
at the foot of the page is 47.

The 18-point alphabet ends at lowercase w. The 22-point setting
shows all the figures and both complete alphabets. The 28-point
setting also has both alphabets, with room for the first four
figures alone. The examples in words are editorial.

Compare the short J and the small tail of Q in No. 4 at the
top of the page with No. 5. In No. 5 the stroke on the left of
J rises almost to mid-height. The tail of Q turns back towards
the bottom of the bowl. The ear of g rises diagonally and the
y continues down in one straight stroke. All three settings
of No. 5 have the distinctive J and Q.

## Drawing

I used the 28-point setting for the capitals and most of
the lowercase. I took f and j from the 22-point setting.
At 28 points the top of f overhangs g and the lower end
of j runs back below i. At 22 points the end of f occupies
the last column in the crop. The next column meets g
further down the line.

I allowed for the slope of each baseline. The capitals
rise to 700 and the flat lowercase to 480. The two bowls
of g are different widths and the tip of the ear reaches
well beyond the upper bowl. I kept the long foot on a
and the small flare on the bottom of R.

The figures are all from the 22-point setting. From 2 to
0 their centres are about 432 units apart. I gave each
figure that advance and set the word space at 227.
The curves are in condensed.json. The selected word, body and
crop for each drawn sort are in inventory.json. Character indices
start at zero and omit spaces. Subtract drawing_offset_x from
the final x coordinate before applying the two rows of
drawing_to_image to (x, y, 1). The result is a point on the
upright source page in pixels measured from the top left.

To assemble the import font from the project root run

    PYTHONPATH=scripts python collection/farmer-gothic-condensed-no5-1897/source/prepare.py --output GothicCondensed5.otf

Standard builds use font.ttx.
