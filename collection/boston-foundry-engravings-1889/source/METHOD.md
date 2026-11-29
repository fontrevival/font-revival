# The foundry engraving and trade mark

The unnumbered frontispiece shows the Boston Type Foundry at Milk and Kilby
Streets. The lower-right inscription reads “Russell & Richardson Sc. Boston.”
The source is the archive leaf, with the frame and surrounding notices in
context. The upper edge is a shallow arch. A measured rigid rotation follows
the straight bottom line, and the tracing recipe excludes one small mark on
blank paper outside the arch.

The large overlapping-coin illustration in the printed p. 73 section divider
uses a different lettering and wreath and separate TRADE and MARK cartouches.
The publisher's small ribbon emblem on printed pp. 4 and 57 instead matches
the already revived p. 258 impression. Those witnesses remain available for
comparison in the native pages.

The direct crops, source measurements and tracing recipes accompany the
OpenType master. Monochrome preserves the principal engraved forms and the
three-tone SVG preserves fine ink where the photographic contrast supports it.
The tones use disjoint native masks, fitted to cubic paths at the same scale.
They represent printing strength within the scan. Detailed typography and
engraver lettering are best viewed at large sizes.

## Dense font delivery

`font-parts.json` records default OpenType `ccmp` pieces for uniE000. The complete fitted outline is split at overlapping boundaries so each piece fits renderer limits. Only the final piece advances; the encoded icon and overall spacing remain unchanged. `truetype-glyphs/` retains a simplified compatibility outline for applications without shaping. Downloadable fonts contain encoded monochrome icons and private assembly pieces; the complete tone layers remain in the canonical master and SVG artwork.

Retraced zero-area clipping edges are removed from the six delivery pieces
with Skia PathOps 0.9.0. The outline intersections retain
1/64-unit precision. The monochrome PDF proof and shaped glyph render
without the clipping-edge lines.
