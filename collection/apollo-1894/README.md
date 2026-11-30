# Apollo 1894

An even-stroked display face with pointed terminals and distinctive descending lowercase strokes.

![Apollo 1894 specimen](specimens/preview.png)

**1894 · Regular · Version 1.000 · 68 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Apollo1894-Regular.otf) · [TTF](fonts/Apollo1894-Regular.ttf) · [WOFF2](web/Apollo1894-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Apollo 1894"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the consulted specimens

**Foundry:** John Ryan Foundry and American Type Founders, specimen sellers

**Observed:** Ryan's twelve-point alphabet gives A–Z and a separately printed round E. Native matching ATF samples supply a–z, all ten figures, dollar, period, comma, semicolon and hyphen.

**Reconstructed:** Spacing and metrics align the printed evidence at one digital size. The space advance and OpenType mapping are digital additions.

## Sources

1. [Latest and Standard Faces in Type, John Ryan Foundry (1894), Apollo, printed p. 208, archive leaf 214](https://archive.org/details/lateststandardfa00ryan/page/n214/mode/1up) — 1894 United States publication, public domain by age. Original archives retain the exact JP2 member. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
2. [American Type Founders Desk Book (1898), New York Public Library copy, Apollo Series, printed p. 497, archive leaf 514](https://archive.org/details/ATF1898DeskBook/page/n514/mode/1up) — 1898 United States publication digitized from the New York Public Library copy. The archived institutional source is marked public domain. [Rights basis](https://archive.org/metadata/ATF1898DeskBook).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build apollo-1894
python scripts/fontrevival.py check apollo-1894
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph apollo-1894 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
