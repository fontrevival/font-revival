# Almah 1890

Swelled italic display lettering with curled capitals, compact lower-case forms and old-style numerals.

![Almah 1890 specimen](specimens/preview.png)

**1890 · Regular · Version 1.000 · 74 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Almah1890-Regular.otf) · [TTF](fonts/Almah1890-Regular.ttf) · [WOFF2](web/Almah1890-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Almah 1890"`. Designed for display sizes.

## Design

**Designer:** Henry Brehmer

**Foundry:** Lindsay Type Foundry

**Observed:** Complete historical uppercase and lowercase alphabets, ten figures and observed punctuation. Matching enlarged impressions come from Lindsay leaf 189 and the primary alphabet from US design patent D20,192.

**Reconstructed:** The visible forms all follow historical impressions. A modern word space and a typographic apostrophe alias are included. Source impressions share one scalable master.

## Sources

1. [Henry Brehmer, US design patent D20,192 (October 7, 1890), original type impression plate](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D020192) — United States federal patent publication, 1890. Public domain. The digitized patent and extracted native plate are retained. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D020192).
2. [Specimen of printing types made by the Lindsay Type Foundry (1890), Almah, unnumbered archive leaf 189](https://archive.org/details/specimenofprinti00lind/page/n189/mode/1up) — 1890 United States publication in the public domain. Library of Congress copy and Internet Archive digitization. [Rights basis](https://archive.org/metadata/specimenofprinti00lind).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build almah-1890
python scripts/fontrevival.py check almah-1890
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph almah-1890 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
