# Arcade 1889

Charles E. Heyer’s historical Arcade design.

![Arcade 1889 specimen](specimens/preview.png)

**1889 · Regular · Version 1.000 · 74 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Arcade1889-Regular.otf) · [TTF](fonts/Arcade1889-Regular.ttf) · [WOFF2](web/Arcade1889-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Arcade 1889"`. Designed for display sizes.

## Design

**Designer:** Charles E. Heyer

**Foundry:** Barnhart Bros. & Spindler

**Observed:** Arcade combines very wide capitals with curved finishing strokes on L and U, round outer sides on M and W, and a diagonal inner finish on G. The page also identifies a separately labelled 6-point No. 1. The original patent matches the main Arcade body.

**Reconstructed:** The outline sources record individual patent and catalogue images. Measured patent proportions set the advance and letter height. The larger catalogue impressions supply clearer outlines where registered.

## Sources

1. [Charles E. Heyer, United States design patent D18,968, March 19, 1889, p. 1](https://patents.google.com/patent/USD18968S/en) — United States federal patent publication, 1889. Public domain. [Rights basis](https://patents.google.com/patent/USD18968S/en).
2. [Barnhart Bros. & Spindler, Pony Specimen Book and Price List (1893–94), printed p. 210](https://books.google.com/books?id=WQdQAAAAYAAJ&pg=PA210) — 1893–94 United States publication, public domain by age. New York Public Library copy digitized by Google. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348530).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build arcade-1889
python scripts/fontrevival.py check arcade-1889
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph arcade-1889 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
