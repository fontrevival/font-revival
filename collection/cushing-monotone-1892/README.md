# Cushing Monotone 1892

The original unnumbered Cushing Monotone, an even-stroked Roman with a narrow lowercase and lining figures.

![Cushing Monotone 1892 specimen](specimens/preview.png)

**1892 · Regular · Version 1.000 · 75 characters · MIT or SIL OFL 1.1**

[OTF](fonts/CushingMonotone-1892-Regular.otf) · [TTF](fonts/CushingMonotone-1892-Regular.ttf) · [WOFF2](web/CushingMonotone-1892-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Cushing Monotone 1892"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the consulted specimens

**Foundry:** Central Type Foundry, St. Louis

**Observed:** The two full alphabets, Æ, Œ, æ, œ, ampersand, six punctuation signs and figures 1, 4, 9 and 2 are traced from the 1892 specimen. Six lining figures come from the same unnumbered 10-point design in the 1898 Dickinson specimen.

**Reconstructed:** Native impressions keep proportional spacing in the digital design. The ASCII apostrophe uses the observed right apostrophe drawing.

## Sources

1. [Popular Designs for Artistic Printers, Central and Boston Type Foundries (1892), Cushing Monotone, archive leaf 26](https://archive.org/details/CentralBoston1892Specimen/page/n26/mode/1up) — 1892 United States publication, public domain by age. The archived JP2 member is retained unchanged. [Rights basis](https://archive.org/metadata/CentralBoston1892Specimen).
2. [Desk Book of Printing Types, Dickinson branch, American Type Founders Company (1898), Cushing Monotone, printed p. 100, archive leaf 122](https://archive.org/details/deskbookofprinti00amer/page/n122/mode/1up) — 1898 United States publication, public domain by age. The archived JP2 member is retained unchanged. [Rights basis](https://archive.org/metadata/deskbookofprinti00amer).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build cushing-monotone-1892
python scripts/fontrevival.py check cushing-monotone-1892
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph cushing-monotone-1892 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
