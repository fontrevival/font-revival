# Sterling 1890

Charles E. Heyer’s single-case Sterling display type.

![Sterling 1890 specimen](specimens/preview.png)

**1890 · Regular · Version 1.000 · 74 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Sterling1890-Regular.otf) · [TTF](fonts/Sterling1890-Regular.ttf) · [WOFF2](web/Sterling1890-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Sterling 1890"`. Designed for display sizes.

## Design

**Designer:** Charles E. Heyer

**Foundry:** Barnhart Bros. & Spindler

**Observed:** Sterling has curled transverse strokes on A and H, an angular G, and original curled options for E and L. The patent prints the complete capitals, ten figures, and the original punctuation.

**Reconstructed:** The digital outlines follow the U.S. patent and matching commercial impressions. The source inventory records the original alternate sorts and the selected outline witness for each character.

## Sources

1. [Charles E. Heyer, U.S. design patent D20,205, October 14, 1890, drawing sheet](https://patents.google.com/patent/USD20205S/en) — United States federal patent publication, public domain. [Rights basis](https://patents.google.com/patent/USD20205S/en).
2. [Pony Specimen Book and Price List, 1893–94, printed p. 237](https://books.google.com/books?id=WQdQAAAAYAAJ&pg=PA237) — United States publication, 1893–94, public domain by age. New York Public Library copy. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348530).
3. [Barnhart No. 9 specimen book, Lining Sterling, printed p. 317, PDF leaf 335](https://archive.org/details/bookoftypespecim00barnrich/page/317/mode/2up) — United States historical specimen, public domain by age. University of California Libraries copy. [Rights basis](https://archive.org/details/bookoftypespecim00barnrich).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build sterling-1890
python scripts/fontrevival.py check sterling-1890
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph sterling-1890 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
