# Freak 1889

Ernst Lauschke’s historical Freak design.

![Freak 1889 specimen](specimens/preview.png)

**1889 · Regular · Version 1.000 · 77 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Freak1889-Regular.otf) · [TTF](fonts/Freak1889-Regular.ttf) · [WOFF2](web/Freak1889-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Freak 1889"`. Designed for display sizes.

## Design

**Designer:** Ernst Lauschke

**Foundry:** Barnhart Bros. & Spindler

**Observed:** Freak has irregularly tapered stems and characteristic open joints in B, D, P, R, b, d, p, and q. The patent contains both alphabets, ten figures, punctuation, and two ornaments. The commercial showing confirms an opposite-facing terminal used at the beginning of lines.

**Reconstructed:** The outline sources record individual patent and catalogue images. Measured patent proportions set the advance and letter height. The larger catalogue impressions supply clearer outlines where registered.

## Sources

1. [Ernst Lauschke, United States design patent D18,969, March 19, 1889, p. 1](https://patents.google.com/patent/USD18969S/en) — United States federal patent publication, 1889. Public domain. [Rights basis](https://patents.google.com/patent/USD18969S/en).
2. [Barnhart Bros. & Spindler, Pony Specimen Book and Price List (1893–94), printed p. 286](https://books.google.com/books?id=WQdQAAAAYAAJ&pg=PA286) — 1893–94 United States publication, public domain by age. New York Public Library copy digitized by Google. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348530).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build freak-1889
python scripts/fontrevival.py check freak-1889
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph freak-1889 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
