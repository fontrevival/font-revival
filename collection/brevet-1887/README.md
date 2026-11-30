# Brevet 1887

Ernst Lauschke’s historical Brevet design.

![Brevet 1887 specimen](specimens/preview.png)

**1887 · Regular · Version 1.000 · 74 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Brevet1887-Regular.otf) · [TTF](fonts/Brevet1887-Regular.ttf) · [WOFF2](web/Brevet1887-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Brevet 1887"`. Designed for display sizes.

## Design

**Designer:** Ernst Lauschke

**Foundry:** Barnhart Bros. & Spindler

**Observed:** The patent shows the complete two alphabets, figures and punctuation. It also includes alternate m and n. The larger Pony lettering confirms the angled interior rules and curved descending terminals.

**Reconstructed:** The patent impressions supply the shapes and relative heights. Row alignment removes the slight scan angle. Intercharacter spacing follows the measured shapes.

## Sources

1. [Ernst Lauschke, US design patent D17,698, September 6, 1887, p. 1](https://patents.google.com/patent/USD17698S/en) — United States federal patent publication, 1887. Public domain. [Rights basis](https://patents.google.com/patent/USD17698S/en).
2. [Barnhart Bros. & Spindler, Pony Specimen Book and Price List (1893–94), printed p. 183](https://books.google.com/books?id=WQdQAAAAYAAJ&pg=PA183) — 1893–94 United States publication, public domain by age. New York Public Library copy digitized by Google. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348530).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build brevet-1887
python scripts/fontrevival.py check brevet-1887
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph brevet-1887 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
