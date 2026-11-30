# Dormer 1888

An angular, high-contrast display face with low lowercase bodies and long straight vertical strokes.

![Dormer 1888 specimen](specimens/preview.png)

**1888 · Regular · Version 1.000 · 74 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Dormer1888-Regular.otf) · [TTF](fonts/Dormer1888-Regular.ttf) · [WOFF2](web/Dormer1888-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Dormer 1888"`. Designed for display sizes.

## Design

**Designer:** Ernst Lauschke

**Foundry:** Barnhart Brothers & Spindler

**Observed:** Complete uppercase and lowercase, numerals and ten signs in the original patent. The matching Pony Dormer Series shows two cast bodies and four cleaner revived outlines.

**Reconstructed:** The historical impressions give the complete letterforms. Digital spacing and a standard apostrophe alias accompany the original outlines. The shorter h, m and n are available as a stylistic set.

## Sources

1. [Ernst Lauschke, original United States design patent D18,606, September 11, 1888](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D018606) — Federal United States patent publication, 1888. Public domain. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D018606).
2. [Pony Specimen Book and Price List (1893–1894), Dormer Series, printed p. 274](https://books.google.com.au/books?id=WQdQAAAAYAAJ&focus=viewport&pg=PA274) — Nineteenth-century United States publication in the public domain. New York Public Library copy digitized by Google Books. [Rights basis](https://catalog.hathitrust.org/Record/008609009).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build dormer-1888
python scripts/fontrevival.py check dormer-1888
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph dormer-1888 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
