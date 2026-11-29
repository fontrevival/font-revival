# Condensed Geometric 1883

Narrow square-countered display lettering with hairline strokes and seven optional descending capitals.

![Condensed Geometric 1883 specimen](specimens/preview.png)

**1883 · Regular · Version 1.000 · 79 characters · MIT or SIL OFL 1.1**

[OTF](fonts/CondensedGeometric1883-Regular.otf) · [TTF](fonts/CondensedGeometric1883-Regular.ttf) · [WOFF2](web/CondensedGeometric1883-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Condensed Geometric 1883"`. Designed for display sizes.

## Design

**Designer:** James A. St. John (named patentee)

**Foundry:** Central Type Foundry

**Observed:** The complete 1883 patent inventory supplies capitals, lowercase, figures, ligatures, and marks. Boston and later Central and ATF settings corroborate exact outline construction and provide larger measurements for the hairline strokes.

**Reconstructed:** The linework was fitted to registered source contours and squared using the original orthogonal construction. The single master has digital spacing and preserves the historical stroke contrast and seven separately engraved descending capitals.

## Sources

1. [James A. St. John, U.S. design patent D13,557 (1883), complete alphabet](https://patents.google.com/patent/USD13557S/en) — United States patent illustration published in 1883. Public domain in the United States. [Rights basis](https://patents.google.com/patent/USD13557S/en).
2. [Boston Type Foundry, Specimen Book (1889), printed p. 156](https://archive.org/details/specimenbookfrom00unse/page/n162/mode/1up) — 1889 United States publication in the public domain. Library of Congress copy, Internet Archive digitization. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
3. [Central and Boston Type Foundries, Popular Designs for Artistic Printers (1892), archive leaf 49](https://archive.org/details/CentralBoston1892Specimen/page/n49/mode/1up) — 1892 United States publication in the public domain. University of Michigan copy, Google Books and HathiTrust digitization. [Rights basis](https://archive.org/metadata/CentralBoston1892Specimen).
4. [American Type Founders, Pacific Coast Blue Book (1896), printed p. 367](https://archive.org/details/pacificcoastblue00amerrich/page/n371/mode/1up) — 1896 United States publication in the public domain. University of California Libraries copy, Internet Archive digitization. [Rights basis](https://archive.org/metadata/pacificcoastblue00amerrich).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build condensed-geometric-1883
python scripts/fontrevival.py check condensed-geometric-1883
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph condensed-geometric-1883 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
