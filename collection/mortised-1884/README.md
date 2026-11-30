# Mortised 1884

High-contrast display capitals with recessed shapes formerly used to fit smaller metal sorts between larger letters.

![Mortised 1884 specimen](specimens/preview.png)

**1884 · Regular · Version 1.000 · 37 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/Mortised1884-Regular.otf) · [TTF](fonts/Mortised1884-Regular.ttf) · [WOFF2](web/Mortised1884-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Mortised 1884"`. Designed for display sizes.

## Design

**Designer:** Herman Ihlenburg

**Foundry:** MacKellar, Smiths & Jordan. Also shown by the John Ryan Foundry.

**Observed:** A–Z and six alternate widths in the Ryan specimen and original design patent. The native ATF witness supplies improved impressions of all ten printed figures.

**Reconstructed:** Digital spacing, alignment and alternate-width mapping. Each letter and figure is directly traced.

## Sources

1. [Latest and Standard Faces in Type, John Ryan Foundry (1894), Mortised, printed p. 94, archive leaf 100](https://archive.org/details/lateststandardfa00ryan/page/n100/mode/1up) — 1894 United States publication, public domain by age. This copy retains the original Internet Archive JP2 member. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
2. [Latest and Standard Faces in Type, John Ryan Foundry (1894), Mortised, printed p. 95, archive leaf 101](https://archive.org/details/lateststandardfa00ryan/page/n101/mode/1up) — 1894 United States publication, public domain by age. This copy retains the original Internet Archive JP2 member. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
3. [U.S. design patent D15,556, Herman Ihlenburg, November 18, 1884](https://patentimages.storage.googleapis.com/pdfs/USD15556.pdf) — U.S. federal patent from 1884, public domain. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D015556).
4. [American Type Founders Desk Book (1898), New York Public Library copy, Mortised Series, printed p. 375, archive leaf 388](https://archive.org/details/ATF1898DeskBook/page/n388/mode/1up) — 1898 United States publication, digitized from the New York Public Library copy, marked public domain. [Rights basis](https://archive.org/metadata/ATF1898DeskBook).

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
