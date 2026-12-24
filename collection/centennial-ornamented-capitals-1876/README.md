# Centennial Ornamented Capitals 1876

Sloping script capitals within individually engraved panels of hatchwork, curled leaves and scrolls.

![Centennial Ornamented Capitals 1876 specimen](specimens/preview.png)

**1876 · Regular · Version 1.001 · 27 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/CentennialOrnamentedCapitals1876-Regular.otf) · [TTF](fonts/CentennialOrnamentedCapitals1876-Regular.ttf) · [WOFF2](web/CentennialOrnamentedCapitals1876-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Centennial Ornamented Capitals 1876"`. Designed for display sizes.

## Design

**Designer:** Peter A. Jordan (script). Ornament engraver unidentified.

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** The full alphabet on page 64 of the Eleventh Book. The 1876 Handy Book and the 1892 Compact Book supply larger examples and individual ornamental initials set in words. The ordinary script occurs on Peter A. Jordan’s 1875 patent plate.

**Reconstructed:** The scrolls, hatching and relief around the pen strokes are redrawn. Local curvature, terminals and hatch spacing are inferred across weak, broken or filled areas. Letter spacing, the space and row alignment are digital.

## Sources

1. [MacKellar, Smiths & Jordan, Eleventh Book, Centennial Script, printed p. 64 (Library of Congress, original 1878 edition)](https://archive.org/details/eleventhbookofsp00mack/page/n71/mode/1up) — Original United States printing specimen, public domain by age. Original native Internet Archive JP2 member. [Rights basis](https://archive.org/metadata/eleventhbookofsp00mack).
2. [MacKellar, Smiths & Jordan, Eleventh Book, Centennial Script, printed p. 64 (Cornell University Library, 1885 revised edition)](https://archive.org/details/cu31924032183760/page/n105/mode/1up) — Original United States printing specimen, public domain by age. Original native Internet Archive JP2 member. [Rights basis](https://archive.org/metadata/cu31924032183760).
3. [American Type Founders Company, Collective Specimen, Centennial Script Series, printed p. 237](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-13-script-publicdomain.pdf#page=27) — Original United States type specimen, public domain by age. CircuitousRoot photograph of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-13-script-publicdomain.pdf).
4. [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n45, printed page 39](https://archive.org/details/printershandyboo00mack/page/n45/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
5. [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n54, printed page 50b](https://archive.org/details/specimensofprint00mackrich/page/n54/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
6. [Peter A. Jordan, Design for a Font of Printing-Type, United States design patent 8,420, June 22, 1875](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D008420) — United States design patent published in 1875. Public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D008420).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build centennial-ornamented-capitals-1876
python scripts/fontrevival.py check centennial-ornamented-capitals-1876
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph centennial-ornamented-capitals-1876 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
