# Spencerian Script 1878

Richard Smith’s sloping pen script with shaded downstrokes, sweeping capitals, joined lowercase and oldstyle figures.

![Spencerian Script 1878 specimen](specimens/preview.png)

**1878 · Regular · Version 1.000 · 72 characters · MIT or SIL OFL 1.1**

[OTF](fonts/SpencerianScript1878-Regular.otf) · [TTF](fonts/SpencerianScript1878-Regular.ttf) · [WOFF2](web/SpencerianScript1878-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Spencerian Script 1878"`. Designed for display sizes.

## Design

**Designer:** Richard Smith

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** The 1878 design patent and the printed settings of 1882, 1885, 1892 and 1896 supply both alphabets, figures, long s, signs, punctuation and five optional forms. The patent shows X, Z and z.

**Reconstructed:** Pen curves bridge short breaks in the fine strokes. Bearings, joins, figure advances, word spaces and kerning are fitted for digital composition. The straight apostrophe key shares the curved drawing.

## Sources

1. [Richard Smith, United States Design Patent D10,673, May 7, 1878](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D010673) — United States patent publication of 1878. Public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D010673).
2. [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n42, printed page 40](https://archive.org/details/specimensofprint00mackrich/page/n42/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
3. [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n43, printed page 41](https://archive.org/details/specimensofprint00mackrich/page/n43/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
4. [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n44, printed page 42](https://archive.org/details/specimensofprint00mackrich/page/n44/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
5. [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n48, printed page 46](https://archive.org/details/specimensofprint00mackrich/page/n48/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
6. [American Type Founders Company, Collective Specimen Book, printed page 209, part 13 PDF page 1](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-13-script-publicdomain.pdf#page=1) — Original United States plate published in 1895/6, public domain. CircuitousRoot scan from the Garland facsimile. The original historical page is retained. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
7. [MacKellar, Smiths & Jordan, Philadelphia, 1885, Spencerian Script, printed page 55](https://archive.org/details/cu31924032183760/page/n63/mode/1up) — United States publication of 1885. Public domain by age. Cornell University copy. [Rights basis](https://archive.org/details/cu31924032183760).
8. [MacKellar, Smiths & Jordan, Philadelphia, 1885, Spencerian Script, printed page 56](https://archive.org/details/cu31924032183760/page/n65/mode/1up) — United States publication of 1885. Public domain by age. Cornell University copy. [Rights basis](https://archive.org/details/cu31924032183760).
9. [Cincinnati Type Foundry, Fifteenth Book of Specimens, 1882, printed page 63](https://archive.org/details/fifteenthbookofs00cincrich/page/n93/mode/1up) — United States publication of 1882. Public domain by age. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build spencerian-script-1878
python scripts/fontrevival.py check spencerian-script-1878
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph spencerian-script-1878 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
