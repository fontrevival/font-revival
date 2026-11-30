# Lightface Challenge 1893

The light, extended italic named Lightface Challenge in the Pony specimen.

![Lightface Challenge 1893 specimen](specimens/preview.png)

**1893 · Regular · Version 1.000 · 74 characters · MIT or SIL OFL 1.1**

[OTF](fonts/LightfaceChallenge1893-Regular.otf) · [TTF](fonts/LightfaceChallenge1893-Regular.ttf) · [WOFF2](web/LightfaceChallenge1893-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Lightface Challenge 1893"`. Designed for display sizes.

## Design

**Designer:** Charles E. Heyer (Challenge design)

**Foundry:** Barnhart Bros. & Spindler

**Observed:** The separately labelled light face has the same oblique crossbars, acute serif flags and extended outline proportions as the thin patent impressions. Ordinary Challenge prints comparable settings on the adjacent plate with considerably heavier strokes.

**Reconstructed:** Exact registered patent and catalogue impressions provide the outlines. The patent plate was straightened before its italic sorts were isolated, and the original slant was retained.

## Sources

1. [Charles E. Heyer, U.S. design patent D18,037, February 7, 1888, drawing sheet](https://patents.google.com/patent/USD18037S/en) — United States federal patent publication, public domain. [Rights basis](https://patents.google.com/patent/USD18037S/en).
2. [Pony Specimen Book and Price List, 1893–94, printed p. 252. Lightface Challenge title and small body specimen](https://books.google.com/books?id=WQdQAAAAYAAJ&pg=PA252) — United States publication, 1893–94, public domain by age. New York Public Library copy. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348530).
3. [Pony Specimen Book and Price List, 1893–94, printed p. 253. Lightface Challenge continuation](https://books.google.com/books?id=WQdQAAAAYAAJ&pg=PA253) — United States publication, 1893–94, public domain by age. New York Public Library copy. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348530).
4. [Pony Specimen Book and Price List, 1893–94, printed p. 251. Ordinary Challenge weight comparison](https://books.google.com/books?id=WQdQAAAAYAAJ&pg=PA251) — United States publication, 1893–94, public domain by age. New York Public Library copy. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348530).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build lightface-challenge-1893
python scripts/fontrevival.py check lightface-challenge-1893
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph lightface-challenge-1893 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
