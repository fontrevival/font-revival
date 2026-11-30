# Elite 1884

An angular display face with slender strokes, hooked contours and unusual diagonal details.

![Elite 1884 specimen](specimens/preview.png)

**1884 · Regular · Version 1.000 · 74 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Elite1884-Regular.otf) · [TTF](fonts/Elite1884-Regular.ttf) · [WOFF2](web/Elite1884-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Elite 1884"`. Designed for display sizes.

## Design

**Designer:** Charles E. Heyer

**Foundry:** Barnhart Brothers & Spindler

**Observed:** Complete capitals, lowercase, figures, punctuation and original alternatives printed in D14,949 and matched by the named Pony Elite settings.

**Reconstructed:** Original outlines follow careful native crop measurements. The digital spacing and standard apostrophe alias accompany the printed character set.

## Sources

1. [Charles E. Heyer design patent D14,949, original type impressions, April 8, 1884](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014949) — Federal United States patent publication, 1884. Public domain. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014949).
2. [Pony Specimen Book and Price List (1893–1894), Elite Faces, printed p. 284](https://books.google.com.au/books?id=WQdQAAAAYAAJ&focus=viewport&pg=PA284) — Nineteenth-century United States publication in the public domain. New York Public Library copy digitized by Google Books. [Rights basis](https://catalog.hathitrust.org/Record/008609009).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build elite-1884
python scripts/fontrevival.py check elite-1884
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph elite-1884 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
