# Olive 1886

Julius Guildenstine’s ornamented Olive display face.

![Olive 1886 specimen](specimens/preview.png)

**1886 · Regular · Version 1.000 · 79 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Olive1886-Regular.otf) · [TTF](fonts/Olive1886-Regular.ttf) · [WOFF2](web/Olive1886-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Olive 1886"`. Designed for display sizes.

## Design

**Designer:** Julius Guildenstine

**Foundry:** Barnhart Bros. & Spindler

**Observed:** Olive combines ornamental curled strokes with strong straight stems. The original patent shows both cases, figures, punctuation, paired AE and OE forms, and a curved C-like logotype with a central mark.

**Reconstructed:** The original type specimens supply each of the digital outlines. Individual records identify larger Pony impressions chosen where they preserve the patent proportions and show cleaner strokes.

## Sources

1. [Julius Guildenstine, U.S. design patent D16,514, February 9, 1886, drawing sheet](https://patents.google.com/patent/USD16514S/en) — United States federal patent publication, public domain. [Rights basis](https://patents.google.com/patent/USD16514S/en).
2. [Pony Specimen Book and Price List, 1893–94, printed p. 245](https://books.google.com/books?id=WQdQAAAAYAAJ&pg=PA245) — United States publication, 1893–94, public domain by age. New York Public Library copy. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348530).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build olive-1886
python scripts/fontrevival.py check olive-1886
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph olive-1886 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
