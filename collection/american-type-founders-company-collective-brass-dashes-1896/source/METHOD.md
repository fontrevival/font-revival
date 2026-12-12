# Brass Dashes

Each design is traced from the clearer of the registered Philadelphia impressions. The original 1878 and 1885 catalogues show all 106 numbers on their brass dash plates. The 1892 setting supplies higher-resolution impressions for a group of smaller numbers. The two American Type Founders Company plates locate each item in the 1896 collective specimen.

The stock register records each source rectangle in reading orientation. For each delivered dash it records the angle of the original straight arms, the rigid grayscale rotation and the bounds of the aligned crop. Run python source/reproduce_crops.py from the family to compare every extracted pixel against the original plate. The font tracing recipe records each ink threshold and exclusion. The source impressions determine the relative proportions of the ornament and its arms.

Forty further order numbers share an ornamental design with a different body, rule length or a previous collection entry. Their canonical links are recorded in the stock register.

## Fine rules

Some faint sections fall just below the contrast of the rest of the dash. Nos. 86 and 90, for example, have a fine rule between the centre and the small beads. These same arrangements appear as Nos. 217 and 214 on printed page 90 of the Cincinnati Type Foundry specimen of 1882. The Philadelphia impressions preserve a faint line all the way across.

The local thresholds in `tracing.json` follow the darker row of pixels in each weak section. Each new adjustment is confined to three rows of the aligned crop, with two columns of overlap on each side. The measurements and earlier recipes are in `fine-rules.json`. The separated elements in Nos. 70 and 78 retain the spaces seen in the repeated impressions. The primary sources, registered crops, advances and encodings are unchanged.
