# Central Time Table Figures 1892

Tabular lining and oldstyle numerals in the light and heavy faces used to separate morning and afternoon timetable entries.

![Central Time Table Figures 1892 specimen](specimens/preview.png)

**1892 · Regular · Version 1.000 · 12 characters · MIT or SIL OFL 1.1**

[OTF](fonts/CentralTimeTableFigures1892-Regular.otf) · [TTF](fonts/CentralTimeTableFigures1892-Regular.ttf) · [WOFF2](web/CentralTimeTableFigures1892-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Central Time Table Figures 1892"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the historical specimen

**Foundry:** Central Type Foundry

**Observed:** All forty figures from the four historical series, light lining No. 31, heavy lining No. 32, light oldstyle No. 33 and heavy oldstyle No. 34.

**Reconstructed:** All numerals follow direct historical impressions. The modern figure cell is one en, with a matching figure space. OpenType features make the four styles available in a single font.

## Sources

1. [Popular Designs for Artistic Printers (1892), Special Figures for Time Tables, unnumbered archive leaf 152](https://archive.org/details/CentralBoston1892Specimen/page/n152/mode/1up) — United States publication from 1892 in the public domain. University of Michigan copy digitized by HathiTrust and offered by Internet Archive. [Rights basis](https://archive.org/metadata/CentralBoston1892Specimen).
2. [Popular Designs for Artistic Printers (1892), Special Figures for Time Tables, unnumbered archive leaf 153](https://archive.org/details/CentralBoston1892Specimen/page/n153/mode/1up) — United States publication from 1892 in the public domain. University of Michigan copy digitized by HathiTrust and offered by Internet Archive. [Rights basis](https://archive.org/metadata/CentralBoston1892Specimen).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build central-time-table-figures-1892
python scripts/fontrevival.py check central-time-table-figures-1892
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph central-time-table-figures-1892 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
