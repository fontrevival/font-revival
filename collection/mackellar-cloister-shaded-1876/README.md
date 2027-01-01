# MacKellar Cloister Shaded 1876

Display capitals with fine detached lines below and to the right of each stroke.

![MacKellar Cloister Shaded 1876 specimen](specimens/preview.png)

**1876 · Regular · Version 1.000 · 43 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/MacKellarCloisterShaded1876-Regular.otf) · [TTF](fonts/MacKellarCloisterShaded1876-Regular.ttf) · [WOFF2](web/MacKellarCloisterShaded1876-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "MacKellar Cloister Shaded 1876"`. Designed for display sizes.

## Design

**Designer:** Richard Smith

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** The Handy Book shows eight sizes of Cloister Shaded on page 217. The ribbon dates Richard Smith’s design to January 21, 1873. The V in PRINTING AND ENGRAVING appears in the 1897 New York specimen.

**Reconstructed:** I compared seven printed pages with Smith’s patent, which supplies Z and the ampersand. I levelled the settings and drew the shade lines separately, using the clearest impressions to measure the gaps. I set spacing and kerning for the shaded letters.

## Sources

1. [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n323, printed page 217](https://archive.org/details/printershandyboo00mack/page/n323/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
2. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n385, printed page 380](https://archive.org/details/eleventhbookofsp00mack/page/n385/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
3. [Cincinnati Type Foundry, Fifteenth Book of Specimens, Compact Edition, 1882, archive n91, printed page 61](https://archive.org/details/fifteenthbookofs00cincrich/page/n91/mode/1up) — United States publication of 1882. Public domain by age. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
4. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n473, printed page 380](https://archive.org/details/cu31924032183760/page/n473/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
5. [Compact Book of Specimens, twentieth issue, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n252, printed page 288](https://archive.org/details/specimensofprint00mackrich/page/n252/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
6. [American Type Founders Company, Specimens of Type, 1896, part 21, printed page 502, PDF page 34](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-21-publicdomain.pdf#page=34) — United States public domain printing of 1896. The reference reproduces an original specimen page from the Garland facsimile. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-21-publicdomain.pdf).
7. [American Type Founders Company, Specimens of Printing Types, New York, 1897, archive n437, printed page 369](https://archive.org/details/specimensofprint00amerrich/page/n437/mode/1up) — United States publication of 1897. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00amerrich).
8. [United States design patent D006351, Richard Smith, 1873-01-21, drawing](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D006351) — Historical United States patent drawing published in 1873. Public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D006351).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build mackellar-cloister-shaded-1876
python scripts/fontrevival.py check mackellar-cloister-shaded-1876
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph mackellar-cloister-shaded-1876 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
