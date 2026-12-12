# Page ornament sources

The 1878 and 1885 frontispieces share the same picture and framing. The lighter scrolls survive clearly in the Library of Congress copy. The preparation script separates these strokes from the paper tint before a slight clockwise rotation squares the horizontal and vertical rails. It also isolates the two foliate sprays on the 1885 brass-braces page by removing connected ink from the adjacent rules and wording. The engraving itself supplies both sprays and the middle pendant. Run the included source preparation script to reproduce these two working images from the archived originals.

Each of the additional three page frames has four impressions of the same ornament. Their individual native positions are recorded in the inventory. Page 237 supplies the bottom-left impression, turned upright. Small exclusions remove the separate ruled frame beside the ornament.

The 1878 quadrate plate preserves the thin open loops and small central dots cleanly. Two opposite impressions on the middle diagram and the repeated rim on the outer diagrams also appear in 1885. The individual native rectangles and deskew angle are in quadrate-ornaments.json. Run prepare_quadrate_ornaments.py to regenerate both registered images.

Glyptic’s companion sorts occur in the original design patent and on three later specimen plates. The 1892 printing preserves the fine rays and spindle beads, and the narrow lance points. The 1885 trefoil preserves the central open ring and both curled terminals. The 1878 print separates the two clusters of three small beads from the divergent strokes. Local exposure in the two bead regions preserves the ink edge, while a lighter exposure recovers the thin strokes. Native rectangles, exposures and comparison locations are in glyptic-ornament-registration.json. Run source/register_glyptic.py to regenerate the registered impressions.

## Cincinnati comparisons

Recover the separate terminals of the floral corner on page 250 from a Cincinnati impression without the adjoining rules. The ornamental corners on page 195 of the 1870 HathiTrust PDF identify the same engraved elements. The 1882 catalogue shows them again at printed 83c, archive leaf n116. The inked shapes from those later Cincinnati impressions are fitted to the established frames and advances. The inventory in `cincinnati-impressions.json` preserves the earlier recipes and identifies both Cincinnati showings.
