# Barnhart Cancelled Figures 1893

Ten independently cast decimal figures with individual cancellation strokes.

![Barnhart Cancelled Figures 1893 specimen](specimens/preview.png)

**1893 · Regular · Version 1.000 · 12 characters · MIT or SIL OFL 1.1**

[OTF](fonts/BarnhartCancelledFigures1893-Regular.otf) · [TTF](fonts/BarnhartCancelledFigures1893-Regular.ttf) · [WOFF2](web/BarnhartCancelledFigures1893-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Barnhart Cancelled Figures 1893"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the historical specimen

**Foundry:** Barnhart Brothers & Spindler

**Observed:** All ten digits match the stock shown in the 1893–94 Pony. The later Barnhart impression preserves their separate cancellation strokes more clearly.

**Reconstructed:** All outlines derive from the clearer second impression at a common scale and baseline. The digital font uses equal advances for the complete set.

## Sources

1. [Pony Specimen Book and Price List (1893–4), printed p. 8, Superior and Cancelled Figures](https://books.google.com.au/books?id=WQdQAAAAYAAJ&pg=PA8&focus=viewport) — Printed in the United States before 1931 and in the public domain. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
2. [Specimen Book No. 9** ([1907]), printed p. 694 / PDF page 734, Cancelled Letters and Figures](https://archive.org/details/bookoftypespecim00barnrich/page/694/mode/1up) — Printed in the United States before 1931 and in the public domain. [Rights basis](https://archive.org/metadata/bookoftypespecim00barnrich).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build barnhart-cancelled-figures-1893
python scripts/fontrevival.py check barnhart-cancelled-figures-1893
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph barnhart-cancelled-figures-1893 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
