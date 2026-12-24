# Stylus 1883

A light, sloping script by Herman Ihlenburg. Its capitals have wide loops and fine cross strokes with dotted ends. The low turns of n and k echo the flourishes under the capitals.

![Stylus 1883 specimen](specimens/preview.png)

**1883 · Regular · Version 1.000 · 78 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Stylus1883-Regular.otf) · [TTF](fonts/Stylus1883-Regular.ttf) · [WOFF2](web/Stylus1883-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Stylus 1883"`. Designed for display sizes.

## Design

**Designer:** Herman Ihlenburg

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** The Philadelphia settings show the short body, long descending strokes, two bars of the hyphen and fine dash. The San Francisco book gives Æ, both currency signs and the z. Later settings supply details of j, q and x. Ihlenburg’s signed plate supplies Q, X, Y and Z and shows both Th and Wh.

**Reconstructed:** The small patent image leaves the hairlines and terminals of Q, X, Y and Z indistinct. Their weight and most of the spiral in Q follow the printed O. The two h combinations use the separate letters fitted to the evidence. Spacing and automatic selection of ligatures are editorial.

## Sources

1. [Herman Ihlenburg, Design for a Font of Printing-Type, United States design patent 13,859, April 17, 1883, drawing and specification](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D013859) — United States design patent drawing published in the nineteenth century. Public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D013859).
2. [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n58, printed page 54](https://archive.org/details/specimensofprint00mackrich/page/n58/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
3. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n95, printed page 62d](https://archive.org/details/cu31924032183760/page/n95/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
4. [Palmer & Rey, Third Revised Specimen Book, San Francisco, 1887, archive n150, printed page 140](https://archive.org/details/thirdrevisedspec00palmrich/page/n150/mode/1up) — United States publication of 1887. Public domain by age. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
5. [American Type Founders Company, Specimens of Type, 1896, part 15, printed page 252, PDF page 1](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-15-publicdomain.pdf#page=1) — United States public domain printing of 1896. The reference is a photograph of an original specimen page in the Garland facsimile. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-15-publicdomain.pdf).
6. [American Type Founders Company, A Desk Book of Printing Types, 1898, archive n554, printed page 564](https://archive.org/details/deskbookofprinti00amer/page/n554/mode/1up) — United States publication of 1898. Public domain by age. [Rights basis](https://archive.org/details/deskbookofprinti00amer).
7. [American Type Founders Company, Desk Book, New York Public Library copy, 1898, archive n504, printed page 487](https://archive.org/details/ATF1898DeskBook/page/n504/mode/1up) — United States publication of 1898. Public domain by age. [Rights basis](https://archive.org/details/ATF1898DeskBook).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build stylus-1883
python scripts/fontrevival.py check stylus-1883
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph stylus-1883 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
