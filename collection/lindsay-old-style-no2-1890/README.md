# Lindsay Old Style No. 2 1890

A book Roman with bracketed serifs, full-height capitals, small capitals and old-style figures.

![Lindsay Old Style No. 2 1890 specimen](specimens/preview.png)

**1890 · Regular · Version 1.000 · 74 characters · MIT or SIL OFL 1.1**

[OTF](fonts/LindsayOldStyleNo2-1890-Regular.otf) · [TTF](fonts/LindsayOldStyleNo2-1890-Regular.ttf) · [WOFF2](web/LindsayOldStyleNo2-1890-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Lindsay Old Style No. 2 1890"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the Lindsay specimen

**Foundry:** Lindsay Type Foundry, New York

**Observed:** The 8-point showing supplies both alphabets, ten old-style figures and punctuation. Its separate small-capital alphabet and ampersand are available through OpenType small-capital substitutions. The corresponding Nonpareil showing supplies a clearer capital X.

**Reconstructed:** Proportional spacing and font metrics register the printed impressions. The straight apostrophe key shares the observed right apostrophe drawing.

## Sources

1. [Specimen of printing types made by the Lindsay Type Foundry (1890), 8 Point Old Style No. 2, archive leaf 73](https://archive.org/details/specimenofprinti00lind/page/n73/mode/1up) — 1890 United States publication, public domain by age. The Library of Congress contributed the scan and reports no known restrictions. Original archived JP2 member retained. [Rights basis](https://archive.org/metadata/specimenofprinti00lind).
2. [Specimen of printing types made by the Lindsay Type Foundry (1890), Nonpareil Old Style No. 2, archive leaf 69](https://archive.org/details/specimenofprinti00lind/page/n69/mode/1up) — 1890 United States publication, public domain by age. The Library of Congress contributed the scan and reports no known restrictions. Original archived JP2 member retained. [Rights basis](https://archive.org/metadata/specimenofprinti00lind).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build lindsay-old-style-no2-1890
python scripts/fontrevival.py check lindsay-old-style-no2-1890
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph lindsay-old-style-no2-1890 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
