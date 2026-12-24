# School Text 1876

Herman Ihlenburg’s shaded blackletter with pointed shoulders, paired uprights and curled terminals. A fine second line follows the strokes below and to the right.

![School Text 1876 specimen](specimens/preview.png)

**1876 · Regular · Version 1.000 · 65 characters · MIT or SIL OFL 1.1**

[OTF](fonts/SchoolText1876-Regular.otf) · [TTF](fonts/SchoolText1876-Regular.ttf) · [WOFF2](web/SchoolText1876-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "School Text 1876"`. Designed for display sizes.

## Design

**Designer:** Herman Ihlenburg

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** The settings of 1876, 1878, 1885, 1892 and 1896 supply the figures, punctuation and 34 letters. Ihlenburg’s 1876 patent shows both alphabets, the ten figures and the original long forms of 1 and 4.

**Reconstructed:** The curves follow the sharpest available impression of each stroke. Short breaks in the printed shade are joined. Repeated details in the patent are fitted to the proportions of the metal type. Spacing and kerning are adapted for digital use.

## Sources

1. [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n31, printed page 30](https://archive.org/details/printershandyboo00mack/page/n31/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
2. [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n363, printed page 242](https://archive.org/details/printershandyboo00mack/page/n363/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
3. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n89, printed page 76](https://archive.org/details/eleventhbookofsp00mack/page/n89/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
4. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n125, printed page 76](https://archive.org/details/cu31924032183760/page/n125/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
5. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n589, printed page 516a](https://archive.org/details/cu31924032183760/page/n589/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
6. [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n326, printed page 390](https://archive.org/details/specimensofprint00mackrich/page/n326/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
7. [American Type Founders Company, Specimens of Type, 1896, part 21, printed page 492b, PDF page 22](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-21-publicdomain.pdf#page=22) — United States publication of 1896, public domain by age. Native historical page in the Garland facsimile digitized by CircuitousRoot. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
8. [Herman Ihlenburg, United States Design Patent D8,897, January 11, 1876, drawing on sheet 1](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D008897) — United States design patent of 1876. Public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D008897).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build school-text-1876
python scripts/fontrevival.py check school-text-1876
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph school-text-1876 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
