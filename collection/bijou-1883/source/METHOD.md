# Bijou

Herman Ihlenburg assigned the design to MacKellar, Smiths & Jordan. The
small diagonally ruled bowls, hanging legs of m and n, high spirals of v
and w and the three ornaments tie the unnamed design in United States
patent 13,923 to the printed Bijou. The grant includes the specification
on its second page. The accompanying PNG retains the original drawing
bitmap. Its lines fall to the right by about 44 pixels per thousand.

## Reading the specimens

The fourteen settings in `settings.json` are on four sheets. The reading
windows in `tracing.json` sometimes include part of a neighbour, especially
where a horizontal stroke runs above it.

- MacKellar, Smiths & Jordan, 1885, page 62b. The word phœnix gives the
  two joined bowls. Compare F in February and the common bar in Committee.
- MacKellar, Smiths & Jordan, 1892, page 51. The larger setting provides
  the short A of Annual, the angular M of Motion and the round M of
  Meeting. Axes in the middle setting has a descending A. The date
  October 27 supplies the curled 7. The patent describes a plain 7.
- John Ryan Foundry, 1894, page 211. Here Meeting and Motion exchange the
  two M sorts. The bar joining the f stems in Puffs is clear where the
  1892 printing has a break. This setting also spells labours with a u.
- American Type Founders Company, 1896, page 253. Compare Puffs again.
  The heading gives j. The last setting gives R in Report, the 3 and 0
  in 30th and the capitals of Vulcan Cogwheel.

J, K, Q, X, Y, Z and q come from the alphabet on the patent sheet.
Its fine strokes are faint or broken. The returns of J, Q, X and Y take
their direction from the surviving ends. K continues in the manner of
the long lower arm of k. The specification places a short central stroke
on Z and an inclined one across q. The double treatment follows E, F
and the printed small bowls. The curves and the thickness of the rules
are interpretations at a common scale.

## Drawing and setting

`bijou.py` works down from the cap line to a baseline at 200. The body is
78 units high, the usual upright is 11.2 units wide and the fine lines
are about 2.5 units. The paths are turned upright and enlarged sixfold
for the master. Keep the high curls of H and V as well as v and w
when checking sizes. Compare Hippogriff, Vulcan, Inventors and which.
The dot and the eight rays are separate word dividers. The ray pattern
is shared with the Bijou ornament in the collection.

The ordinary f and t have short bars. Contextual alternates extend
these above short letters and across word divisions, with shorter tips
before the dots of i and j. Each gap takes at most one full extension.
The connected settings in Puffs, Gifts, Committee and the, the stroke
over the i of which and the continuous bar in Invitations guide those
choices. The central t, a and t of the latter share one outline group
between i and io. The choice of lengths for new words and the optical
spacing are editorial. Turn off `calt` to set the individual forms.
Use `ss01` for the low A and `ss02` for the rounded M.

The imported master is `font.ttx`. To reconstruct its input run
`python collection/bijou-1883/source/bijou.py --output Bijou.otf` from
the project root. The drawing coordinates are also in `companions.json`.
