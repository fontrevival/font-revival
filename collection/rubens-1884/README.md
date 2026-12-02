# Rubens 1884

A sharply condensed display face with near-vertical terminals, angled apertures and long pointed serif strokes.

![Rubens 1884 specimen](specimens/preview.png)

**1884 · Regular · Version 1.000 · 72 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Rubens1884-Regular.otf) · [TTF](fonts/Rubens1884-Regular.ttf) · [WOFF2](web/Rubens1884-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Rubens 1884"`. Designed for display sizes.

## Design

**Designer:** John K. Rogers

**Foundry:** Boston Type Foundry

**Observed:** Complete uppercase and lowercase alphabets, ten figures, dollar sign, ampersand and selected punctuation from US design patent D14,964, matched to the original Rubens showings on Pacific pp. 464–465.

**Reconstructed:** Digital spacing and modern mappings. A straight apostrophe also addresses the observed raised comma.

## Sources

1. [John K. Rogers, US design patent D14,964, April 15, 1884](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014964) — Nineteenth-century United States design patent. Public domain as a federal record and by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014964).
2. [D14,964, native monochrome impression plate](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014964) — Nineteenth-century United States design patent. Public domain as a federal record and by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014964).
3. [D14,964, registered impression plate](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014964) — Nineteenth-century United States design patent. Public domain as a federal record and by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014964).
4. [ATF Pacific Coast Blue Book (1896), Rubens, p. 464, archive leaf 468](https://archive.org/details/pacificcoastblue00amerrich/page/n468/mode/1up) — Nineteenth-century United States publication in the public domain. University of California Libraries copy, digitized by Internet Archive. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich/page/n468/mode/1up).
5. [ATF Pacific Coast Blue Book (1896), Rubens, p. 465, archive leaf 469](https://archive.org/details/pacificcoastblue00amerrich/page/n469/mode/1up) — Nineteenth-century United States publication in the public domain. University of California Libraries copy, digitized by Internet Archive. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich/page/n469/mode/1up).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build rubens-1884
python scripts/fontrevival.py check rubens-1884
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph rubens-1884 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
