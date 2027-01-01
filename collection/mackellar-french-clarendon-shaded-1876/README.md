# MacKellar French Clarendon Shaded 1876

A narrow display face with heavy slabs, a hooked Q and fine lines below and to the right of the letters.

![MacKellar French Clarendon Shaded 1876 specimen](specimens/preview.png)

**1876 · Regular · Version 1.001 · 68 characters · MIT or SIL OFL 1.1**

[OTF](fonts/MacKellarFrenchClarendonShaded1876-Regular.otf) · [TTF](fonts/MacKellarFrenchClarendonShaded1876-Regular.ttf) · [WOFF2](web/MacKellarFrenchClarendonShaded1876-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "MacKellar French Clarendon Shaded 1876"`. Designed for display sizes.

## Design

**Designer:** Richard Smith

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** Page 196 of the Handy Book shows nine sizes. A ribbon between the two columns gives the patent date, March 28, 1871. The two loops of g have quite different shapes. The bottom one stretches out like a long oval.

**Reconstructed:** I levelled the print and drew each fine line separately. I used the patent drawing for Z, j, q and the ampersand. It takes some judgement to follow the faint lines and separate the letters from specks on that sheet. Spacing and kerning are new.

## Sources

1. [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n281, printed page 196](https://archive.org/details/printershandyboo00mack/page/n281/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
2. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n407, printed page 392](https://archive.org/details/eleventhbookofsp00mack/page/n407/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
3. [Cincinnati Type Foundry, Fifteenth Book of Specimens, Compact Edition, 1882, archive n82, printed page 52](https://archive.org/details/fifteenthbookofs00cincrich/page/n82/mode/1up) — United States publication of 1882. Public domain by age. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
4. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n505, printed page 392](https://archive.org/details/cu31924032183760/page/n505/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
5. [Compact Book of Specimens, twentieth issue, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n258, printed page 298](https://archive.org/details/specimensofprint00mackrich/page/n258/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
6. [American Type Founders Company, Specimens of Type, 1896, part 21, printed page 493, PDF page 25](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-21-publicdomain.pdf#page=25) — United States public domain printing of 1896. The reference reproduces an original specimen page from the Garland facsimile. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-21-publicdomain.pdf).
7. [United States design patent D004743, Richard Smith, 1871-03-28, drawing](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D004743) — Historical United States patent drawing published in 1871. Public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D004743).
8. [American Type Founders Company, Specimens of Printing Types, New York, 1897, archive n436, printed page 368](https://archive.org/details/specimensofprint00amerrich/page/n436/mode/1up) — United States publication of 1897. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00amerrich).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build mackellar-french-clarendon-shaded-1876
python scripts/fontrevival.py check mackellar-french-clarendon-shaded-1876
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph mackellar-french-clarendon-shaded-1876 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
