# Climax 1888

Charles E. Heyer’s historical Climax design.

![Climax 1888 specimen](specimens/preview.png)

**1888 · Regular · Version 1.000 · 76 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Climax1888-Regular.otf) · [TTF](fonts/Climax1888-Regular.ttf) · [WOFF2](web/Climax1888-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Climax 1888"`. Designed for display sizes.

## Design

**Designer:** Charles E. Heyer

**Foundry:** Barnhart Bros. & Spindler

**Observed:** The Pony labels the plain design as Climax and the design with detached ring-and-dot ornaments as Solar. The commercial showings on pp. 215 and 217 agree with the original patent forms. The two designs share one alphabet, and the stylistic set selects the original Solar letterforms.

**Reconstructed:** The outline sources record individual patent and catalogue images. Measured patent proportions set the advance and letter height. The larger catalogue impressions supply clearer outlines where registered.

## Sources

1. [Charles E. Heyer, United States design patent D18,024, January 24, 1888, p. 1](https://patents.google.com/patent/USD18024S/en) — United States federal patent publication, 1888. Public domain. [Rights basis](https://patents.google.com/patent/USD18024S/en).
2. [Barnhart Bros. & Spindler, Pony Specimen Book and Price List (1893–94), printed p. 215](https://books.google.com/books?id=WQdQAAAAYAAJ&pg=PA215) — 1893–94 United States publication, public domain by age. New York Public Library copy digitized by Google. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348530).
3. [Barnhart Bros. & Spindler, Pony Specimen Book and Price List (1893–94), printed p. 217](https://books.google.com/books?id=WQdQAAAAYAAJ&pg=PA217) — 1893–94 United States publication, public domain by age. New York Public Library copy digitized by Google. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348530).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build climax-1888
python scripts/fontrevival.py check climax-1888
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph climax-1888 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
