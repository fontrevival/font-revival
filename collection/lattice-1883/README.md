# Lattice 1883

Embossed display capitals with parallel engraved hairlines and hooked spurs.

![Lattice 1883 specimen](specimens/preview.png)

**1883 · Regular · Version 1.000 · 48 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Lattice1883-Regular.otf) · [TTF](fonts/Lattice1883-Regular.ttf) · [WOFF2](web/Lattice1883-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Lattice 1883"`. Designed for display sizes.

## Design

**Designer:** Charles E. Heyer

**Foundry:** Barnhart Brothers & Spindler

**Observed:** The complete original historical capitals-only repertoire, figures and signs are printed in patent D14,503. Pony p. 265 gives the named commercial impression and date.

**Reconstructed:** Each contour follows the native source. Fitted paths correct the slight scan-line slope and supply digital spacing. Apostrophe and straight quote share the witnessed outline.

## Sources

1. [Charles E. Heyer, United States design patent D14,503, December 25, 1883](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014503) — Federal United States patent publication, 1883. Public domain. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014503).
2. [Pony Specimen Book and Price List (1893–1894), printed p. 265, Lattice Series](https://books.google.com.au/books?id=WQdQAAAAYAAJ&focus=viewport&pg=PA265) — Nineteenth-century published specimen in the public domain. New York Public Library copy digitized by Google Books. [Rights basis](https://catalog.hathitrust.org/Record/008609009).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build lattice-1883
python scripts/fontrevival.py check lattice-1883
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph lattice-1883 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
