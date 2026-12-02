# Bradley 1896

An American blackletter with dense vertical strokes, split angular counters and distinctive pointed capitals.

![Bradley 1896 specimen](specimens/preview.png)

**1896 · Regular · Version 1.000 · 65 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Bradley1896-Regular.otf) · [TTF](fonts/Bradley1896-Regular.ttf) · [WOFF2](web/Bradley1896-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Bradley 1896"`. Designed for display sizes.

## Design

**Designer:** Herman Ihlenburg

**Foundry:** American Type Founders Company

**Observed:** Both complete letter cases and ten figures witnessed in commercial settings and original patent D27,548. Additional original sorts: &,.

**Reconstructed:** Digital word space, sidebearings and normalization across named specimen bodies.

## Sources

1. [Herman Ihlenburg, U.S. Design Patent D27,548, August 17, 1897](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D027548) — Public-domain historical United States design patent. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D027548).
2. [Herman Ihlenburg, U.S. Design Patent D27,548, August 17, 1897](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D027548) — Public-domain historical United States design patent. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D027548).
3. [Pacific Coast Blue Book (1896), Bradley, printed p. 508](https://archive.org/details/pacificcoastblue00amerrich/page/n512/mode/1up) — Original U.S. printing specimen in the public domain by age. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich/page/n512/mode/1up).
4. [Pacific Coast Blue Book (1896), Bradley, printed p. 509](https://archive.org/details/pacificcoastblue00amerrich/page/n513/mode/1up) — Original U.S. printing specimen in the public domain by age. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich/page/n513/mode/1up).
5. [Desk Book (1898), New York Public Library copy, Bradley, printed p. 428](https://archive.org/details/ATF1898DeskBook/page/n443/mode/1up) — Original U.S. printing specimen in the public domain by age. [Rights basis](https://archive.org/details/ATF1898DeskBook/page/n443/mode/1up).
6. [Handy Specimen Book (1897), Brigham Young University copy, Bradley, printed p. 522](https://archive.org/details/specimensoftypeb00amer/page/n524/mode/1up) — Original U.S. printing specimen in the public domain by age. [Rights basis](https://archive.org/details/specimensoftypeb00amer/page/n524/mode/1up).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build bradley-1896
python scripts/fontrevival.py check bradley-1896
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph bradley-1896 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
