# Ferdinand 1892

An ornamental display face with hooked lowercase endings, pointed figures and long swashes on selected capitals.

![Ferdinand 1892 specimen](specimens/preview.png)

**1892 · Regular · Version 1.000 · 63 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Ferdinand1892-Regular.otf) · [TTF](fonts/Ferdinand1892-Regular.ttf) · [WOFF2](web/Ferdinand1892-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Ferdinand 1892"`. Designed for display sizes.

## Design

**Designer:** Herman Ihlenburg

**Foundry:** MacKellar, Smiths & Jordan Company, later American Type Founders Company

**Observed:** Both complete letter cases and ten figures witnessed in commercial settings and original patent D22,019.

**Reconstructed:** Digital word space, sidebearings and normalization across named specimen bodies.

## Sources

1. [Herman Ihlenburg, U.S. Design Patent D22,019, November 29, 1892](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D022019) — Public-domain historical United States design patent. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D022019).
2. [Herman Ihlenburg, U.S. Design Patent D22,019, November 29, 1892](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D022019) — Public-domain historical United States design patent. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D022019).
3. [Pacific Coast Blue Book (1896), Ferdinand, printed p. 495](https://archive.org/details/pacificcoastblue00amerrich/page/n499/mode/1up) — Original U.S. printing specimen in the public domain by age. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich/page/n499/mode/1up).
4. [Desk Book (1898), New York Public Library copy, Ferdinand, printed p. 346](https://archive.org/details/ATF1898DeskBook/page/n359/mode/1up) — Original U.S. printing specimen in the public domain by age. [Rights basis](https://archive.org/details/ATF1898DeskBook/page/n359/mode/1up).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build ferdinand-1892
python scripts/fontrevival.py check ferdinand-1892
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph ferdinand-1892 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
