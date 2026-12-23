# Marder Luse Weather Signs 1890

Measure the two series on printed page 412 of the Chicago specimen, scan 420.
The first blue flag uses a thin, upright inscription with a stop. Its smaller
setting is another impression. The plain flags, central block, triangle and
overprint square also appear in the [Boston catalogue](../../boston-cuts-1889/).

## Hanging signals

The lower series is a newspaper setting. The colour and forecast belong to
the sign. A blue flag for rain occupies the same space as the winter form
for rain or snow. The price line, type body and item numbers sit outside
the cuts. Read the flags starting at the red streamer. To set the illustrated
forecast with this font, use U+E001, U+E007, U+E002, U+E005 and U+E006
in sequence with no intervening spaces.

The flag bodies span 347 to 349 image pixels along the pole. Use a common
width of 348, with 182 for the red streamer and 60 for the stop. The top
and bottom edges of the rod are at 60 and 94 in the study grid. Level both
rails and square the hanging sides. The median slopes of the long edges in
the clear, cold and rain settings give corrections of 0.395, 0.25 and
0.43 degrees counterclockwise. Measurements accompany the inventory.

Trace the centre lines of the uppercase captions, retaining the smaller
OR and the abbreviations of black and temperature. Compare both printings
of the red streamer, the clear flag and the temperature flag. Restore the
short strokes in the dark fields from the visible rows of broken shading.
Their lengths, the taper in the streamer and the spacing of letters at ink
joins are interpretations.

The grid in `weather_signs.py` starts at the top left. Use four font units
per grid unit, with y reversed. The hanging signs have no sidebearings.
The first series flag stands alone. The editable paths in `companions.json`
are imported into the master for ordinary builds.
