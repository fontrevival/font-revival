# Geometric Antique source method

James A. St. John’s design patent D13,556 from January 30, 1883 gives a
complete alphabet and figures in a heavy square slab. The Boston Type Foundry
prints the same design as Geometric Antique on page 157 of its 1889 book.
Central and Boston's 1892 specimen at archive leaf 104 adds cleaner printings
and additional words. The later ATF Pacific Coast Blue Book, printed page 369,
corroborates that design identity. The sans-serif Geometric Gothic shares the
Boston page with Geometric Antique and is a distinct design with cut corners.

The patent plate provides the rare capitals, lowercase forms, ligatures,
umlauts and several punctuation marks. Its original PDF is retained.
The working plate is the native 2560-by-3300 CCITT image from its first page,
rotated to the letter baseline by a vertical affine correction of 0.032 around
x=680. The recipe references the unaltered native foundry impressions and that
deskewed plate. Local baseline and body cap measurements are recorded separately.

The restoration favors the larger and cleaner foundry impressions where a
matching form is shown. Potrace fits straight polygon edges. The helper consolidates
points within three font units and corrects slightly tilted edges to the
horizontal or vertical construction supported by the plate. Raster crop
cleanup removes detached ink fragments. Same-line cap frames preserve scale,
and punctuation, descenders and diacritics retain their historic roles.
The outlines use a common cap scale and newly spaced word and letter advances.

Reproduce the traced OTF from the repository root using Potrace 1.16.

```sh
PYTHONPATH=scripts python collection/geometric-antique-1883/source/derive.py --output workspace/GeometricAntique1883-Regular.otf
```

The editable `font.ttx` is the collection build input.
