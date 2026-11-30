# Dante 1889

Ernst Lauschke’s historical Dante design.

![Dante 1889 specimen](specimens/preview.png)

**1889 · Regular · Version 1.000 · 77 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Dante1889-Regular.otf) · [TTF](fonts/Dante1889-Regular.ttf) · [WOFF2](web/Dante1889-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Dante 1889"`. Designed for display sizes.

## Design

**Designer:** Ernst Lauschke

**Foundry:** Barnhart Bros. & Spindler

**Observed:** The split B and angular O, terminating wedges, and two flower-like pieces match the patent impression. The right-facing terminal appears reversed on the opposite edge of headlines in the commercial specimen.

**Reconstructed:** The outline sources record individual patent and catalogue images. Measured patent proportions set the advance and letter height. The larger catalogue impressions supply clearer outlines where registered.

## Sources

1. [Ernst Lauschke, United States design patent D18,971, March 19, 1889, p. 1](https://patents.google.com/patent/USD18971S/en) — United States federal patent publication, 1889. Public domain. [Rights basis](https://patents.google.com/patent/USD18971S/en).
2. [Barnhart Bros. & Spindler, Pony Specimen Book and Price List (1893–94), printed p. 211](https://books.google.com/books?id=WQdQAAAAYAAJ&pg=PA211) — 1893–94 United States publication, public domain by age. New York Public Library copy digitized by Google. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348530).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build dante-1889
python scripts/fontrevival.py check dante-1889
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph dante-1889 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
