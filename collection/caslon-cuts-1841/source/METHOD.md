# Historical source preparation

Native JP2 leaves preserve the original context. `crops.json` records native rectangles, quarter-turns, erasures and any measured quadrilateral correction. The lossless PNG crops are the exact tracing inputs. Any local pixel adjustments applied during preparation are retained with the crop record. `tracing.json` records Potrace 1.16 thresholds, component filtering and fitted-curve settings. Monochrome-only adaptive or regional thresholds recover observed faint ink; tonal masks and the sizing frame use the retained grayscale crop. Measured `post_trace_transform` matrices rotate fitted paths without resampling the scan.

`drawings.json` preserves the reviewed monochrome paths; `glyphs/` preserves three disjoint tonal bands at opacities 1, 0.55 and 0.25. The imported CFF master is canonical. Recorded source wear remains where no observed repair is possible. Font units are uniformly scaled, retaining each design’s proportions.

`inventory.json` distinguishes source settings from design identities. Repeated body sizes and compositions refer to their canonical components, including explicit gaps where hidden foldouts or weak impressions prevent extraction. Unresolved identities are preserved without speculative duplicate claims. Standalone decorated letters are illustration assets rather than partial text fonts.

## Font delivery

The densest engravings retain their complete fitted curves through default OpenType `ccmp` shaping. `font-parts.json` fingerprints each canonical outline and lists its registered pieces in `font-parts/`. Each piece fits CFF and TrueType renderer limits; only the last advances. Stable character codes and original spacing are retained. The actual released fonts are compared with the canonical outlines, including fine hatching and inscriptions. Applications without shaping use the binary compatibility drawings in `truetype-glyphs/`; these lose fine detail and should be replaced by the SVG for large artwork. Other recorded font approximations retain the prior display-size review. SVG and tonal artwork preserve the full canonical paths. See the [icon workflow](../../../docs/ICONS.md) for preparation and format checks.

The American Type Founders Company impressions retain the earlier cast proportions and advance widths. The revision record preserves both native sources, traced frame measurements and the replaced recipes.

The newspaper-impressions register records paired Philadelphia impressions, native rectangles and registration matrices. The two photographed leaves preserve different densities of ink. Each source crop keeps the separate engraved strokes within the existing advance.

## Cincinnati impressions of 1882

Separate the fruit, outer foliage and the interlaced strips in the basket. No. 618 in the Cincinnati Type Foundry specimen of 1882, printed page 123, matches the two round fruits, the stems and the open diamonds in the basket. The revised outlines retain the original advances and character assignments. The records in `cincinnati-impressions.json` preserve the earlier recipes, catalogue numbers, source locations, native crops and observations for each comparison.
