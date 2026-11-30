# Huron 1889

A wide display roman with curved terminals, curled bowls and long diagonal tails.

![Huron 1889 specimen](specimens/preview.png)

**1889 · Regular · Version 1.000 · 74 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Huron1889-Regular.otf) · [TTF](fonts/Huron1889-Regular.ttf) · [WOFF2](web/Huron1889-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Huron 1889"`. Designed for display sizes.

## Design

**Designer:** Ernst Lauschke

**Foundry:** Barnhart Brothers & Spindler

**Observed:** Complete historical capitals, lowercase, figures and punctuation from patent D18,970 and matching Huron impressions on Pony p. 278.

**Reconstructed:** The visible shapes follow historical impressions. The digital word space and straight apostrophe alias supplement those direct source forms.

## Sources

1. [Ernst Lauschke, US design patent D18,970, original type impression (March 19, 1889)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D018970) — Federal United States patent publication, 1889. Public domain. Native extracted image retained. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D018970).
2. [Pony Specimen Book and Price List (1893–1894), Huron Series, printed p. 278](https://books.google.com.au/books?id=WQdQAAAAYAAJ&focus=viewport&pg=PA278) — Nineteenth-century United States publication in the public domain. New York Public Library copy digitized by Google Books. [Rights basis](https://catalog.hathitrust.org/Record/008609009).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build huron-1889
python scripts/fontrevival.py check huron-1889
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph huron-1889 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
