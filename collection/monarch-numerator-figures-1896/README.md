# Monarch Numerator Figures 1896

Four original numeral styles for Monarch mechanical numbering wheels.

![Monarch Numerator Figures 1896 specimen](specimens/preview.png)

**1896 · Regular · Version 1.000 · 12 characters · MIT or SIL OFL 1.1**

[OTF](fonts/MonarchNumeratorFigures1896-Regular.otf) · [TTF](fonts/MonarchNumeratorFigures1896-Regular.ttf) · [WOFF2](web/MonarchNumeratorFigures1896-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Monarch Numerator Figures 1896"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the specimen

**Foundry:** American Type Founders Company

**Observed:** All forty decimal figures from the separately named Styles B, C, E and G on the original Monarch Numerator plate.

**Reconstructed:** Digital spaces, optical baseline alignment and measured uniform advances within each wheel style.

## Sources

1. [American Type Founders Pacific Coast Blue Book (1896), Monarch Numerator, p. 82](https://archive.org/details/pacificcoastblue00amerrich/page/n86/mode/1up) — United States publication from 1896 in the public domain. University of California Libraries copy digitized by Internet Archive. [Rights basis](https://archive.org/metadata/pacificcoastblue00amerrich).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build monarch-numerator-figures-1896
python scripts/fontrevival.py check monarch-numerator-figures-1896
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph monarch-numerator-figures-1896 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
