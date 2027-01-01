# MacKellar Cloister 1876

Display capitals with pointed serifs, a broad W and a crossbar that dips to a point in A and H.

![MacKellar Cloister 1876 specimen](specimens/preview.png)

**1876 · Regular · Version 1.000 · 39 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/MacKellarCloister1876-Regular.otf) · [TTF](fonts/MacKellarCloister1876-Regular.ttf) · [WOFF2](web/MacKellarCloister1876-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "MacKellar Cloister 1876"`. Designed for display sizes.

## Design

**Designer:** Richard Smith

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** The Handy Book shows eight sizes of Cloister on page 174. The ribbon gives the date of Richard Smith’s design patent, September 23, 1873. The specimen ends with MODERN FREEDOM.

**Reconstructed:** I compared seven printed pages, levelled each line and drew one set of capitals and figures. Smith’s patent supplies J. The Q comes from EARTHQUAKE in the 1896 American Type Founders Company specimen. I set the spacing and adjusted pairs by eye.

## Sources

1. [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n253, printed page 174](https://archive.org/details/printershandyboo00mack/page/n253/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
2. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n365, printed page 358](https://archive.org/details/eleventhbookofsp00mack/page/n365/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
3. [Cincinnati Type Foundry, Fifteenth Book of Specimens, Compact Edition, 1882, archive n91, printed page 61](https://archive.org/details/fifteenthbookofs00cincrich/page/n91/mode/1up) — United States publication of 1882. Public domain by age. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
4. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n423, printed page 358](https://archive.org/details/cu31924032183760/page/n423/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
5. [Compact Book of Specimens, twentieth issue, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n217, printed page 249](https://archive.org/details/specimensofprint00mackrich/page/n217/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
6. [American Type Founders Company, Specimens of Type, 1896, part 18, printed page 397, PDF page 18](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-18-publicdomain.pdf#page=18) — United States public domain printing of 1896. The reference reproduces an original specimen page from the Garland facsimile. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-18-publicdomain.pdf).
7. [American Type Founders Company, Specimens of Printing Types, New York, 1897, archive n306, printed page 254](https://archive.org/details/specimensofprint00amerrich/page/n306/mode/1up) — United States publication of 1897. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00amerrich).
8. [United States design patent D006893, Richard Smith, 1873-09-23, drawing](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D006893) — Historical United States patent drawing published in 1873. Public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D006893).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build mackellar-cloister-1876
python scripts/fontrevival.py check mackellar-cloister-1876
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph mackellar-cloister-1876 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
