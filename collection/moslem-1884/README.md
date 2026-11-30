# Moslem 1884

Tall, tightly spaced display serif with angular crossbars and alternate descending strokes.

![Moslem 1884 specimen](specimens/preview.png)

**1884 · Regular · Version 1.000 · 73 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Moslem1884-Regular.otf) · [TTF](fonts/Moslem1884-Regular.ttf) · [WOFF2](web/Moslem1884-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Moslem 1884"`. Designed for display sizes.

## Design

**Designer:** John K. Rogers (named patentee)

**Foundry:** Boston Type Foundry

**Observed:** The original 1884 patent and three matching foundry showings provide the full alphabet, figures and punctuation. The 1898 ATF showing supplies uppercase Y, while the patent establishes thirteen alternate shapes. The 1892 specimen supplies the extended K.

**Reconstructed:** Common scale, baseline alignment, spacing and the space sort are editorial. Surface defects were removed from the original impressions.

## Sources

1. [John K. Rogers, US design patent D15,117, July 1, 1884, alphabet plate](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D015117) — United States patent publication. Public domain. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D015117).
2. [Boston Type Foundry, Specimen Book (1889), Moslem, printed p. 189](https://archive.org/details/specimenbookfrom00unse/page/n195/mode/1up) — Library of Congress copy. Public domain in the United States. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
3. [Central and Boston Type Foundries, Popular Designs for Artistic Printers (1892), archive leaf 95](https://archive.org/details/CentralBoston1892Specimen/page/n95/mode/1up) — University of Michigan copy. Public domain in the United States. [Rights basis](https://archive.org/metadata/CentralBoston1892Specimen).
4. [American Type Founders, Desk Book of Printing Types (1898), printed p. 455](https://archive.org/details/deskbookofprinti00amer/page/n457/mode/1up) — Internet Archive digitization. Public domain in the United States. [Rights basis](https://archive.org/metadata/deskbookofprinti00amer).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build moslem-1884
python scripts/fontrevival.py check moslem-1884
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph moslem-1884 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
