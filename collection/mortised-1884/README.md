# Mortised 1884

High-contrast display capitals with recessed shapes formerly used to fit smaller metal sorts between larger letters.

![Mortised 1884 specimen](specimens/preview.png)

**1884 · Regular · Version 1.001 · 37 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/Mortised1884-Regular.otf) · [TTF](fonts/Mortised1884-Regular.ttf) · [WOFF2](web/Mortised1884-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Mortised 1884"`. Designed for display sizes.

## Design

**Designer:** Herman Ihlenburg

**Foundry:** MacKellar, Smiths & Jordan. Also shown by the John Ryan Foundry.

**Observed:** The 1892 Compact Book and John Ryan Foundry specimen show the same capitals, figures and six alternate widths. The design patent supplies the large forms of B, G, U and Z. The Desk Book repeats the figures.

**Reconstructed:** The drawings follow the printed outlines with regularized baselines, reinforced hairlines and interpreted figure terminals. The two widths are mapped to a stylistic set. Spacing is editorial.

## Sources

1. [Latest and Standard Faces in Type, John Ryan Foundry (1894), Mortised, printed p. 94, archive leaf 100](https://archive.org/details/lateststandardfa00ryan/page/n100/mode/1up) — 1894 United States publication, public domain by age. This copy retains the original Internet Archive JP2 member. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
2. [Latest and Standard Faces in Type, John Ryan Foundry (1894), Mortised, printed p. 95, archive leaf 101](https://archive.org/details/lateststandardfa00ryan/page/n101/mode/1up) — 1894 United States publication, public domain by age. This copy retains the original Internet Archive JP2 member. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
3. [U.S. design patent D15,556, Herman Ihlenburg, November 18, 1884](https://patentimages.storage.googleapis.com/pdfs/USD15556.pdf) — U.S. federal patent from 1884, public domain. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D015556).
4. [American Type Founders Company Desk Book (1898), New York Public Library copy, Mortised Series, printed p. 375, archive leaf 388](https://archive.org/details/ATF1898DeskBook/page/n388/mode/1up) — 1898 United States publication, digitized from the New York Public Library copy, marked public domain. [Rights basis](https://archive.org/metadata/ATF1898DeskBook).
5. [Compact Book of Specimens, twentieth issue, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n164, printed page 178](https://archive.org/details/specimensofprint00mackrich/page/n164/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
6. [Compact Book of Specimens, twentieth issue, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n165, printed page 179](https://archive.org/details/specimensofprint00mackrich/page/n165/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
7. [Herman Ihlenburg, U.S. design patent D15,556, first plate, 1884. Image from the patent PDF.](https://patentimages.storage.googleapis.com/pdfs/USD15556.pdf) — U.S. federal patent from 1884, public domain. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D015556).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build mortised-1884
python scripts/fontrevival.py check mortised-1884
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph mortised-1884 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
