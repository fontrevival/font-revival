# Sentry 1887

Charles E. Heyer’s historical Sentry design.

![Sentry 1887 specimen](specimens/preview.png)

**1887 · Regular · Version 1.000 · 74 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Sentry1887-Regular.otf) · [TTF](fonts/Sentry1887-Regular.ttf) · [WOFF2](web/Sentry1887-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Sentry 1887"`. Designed for display sizes.

## Design

**Designer:** Charles E. Heyer

**Foundry:** Barnhart Bros. & Spindler

**Observed:** The original patent and Pony show strongly condensed type with irregular, sharply cut terminals. The patent includes larger and smaller cases, figures and punctuation. Historic extended H, M and N are retained as alternatives. The right stroke of lowercase u is taller than its neighbours, as it is in the patent specimen.

**Reconstructed:** The outline sources record individual patent and catalogue images. Measured patent proportions set the advance and letter height. The larger catalogue impressions supply clearer outlines where registered.

## Sources

1. [Charles E. Heyer, United States design patent D17,668, August 30, 1887, p. 1](https://patents.google.com/patent/USD17668S/en) — United States federal patent publication, 1887. Public domain. [Rights basis](https://patents.google.com/patent/USD17668S/en).
2. [Barnhart Bros. & Spindler, Pony Specimen Book and Price List (1893–94), printed p. 222](https://books.google.com/books?id=WQdQAAAAYAAJ&pg=PA222) — 1893–94 United States publication, public domain by age. New York Public Library copy digitized by Google. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348530).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build sentry-1887
python scripts/fontrevival.py check sentry-1887
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph sentry-1887 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
