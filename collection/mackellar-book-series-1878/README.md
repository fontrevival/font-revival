# MacKellar Book Series 1878

The foundry’s Sixth Uniform Series Roman, with bracketed serifs, a small curled Q tail and original lining figures.

![MacKellar Book Series 1878 specimen](specimens/preview.png)

**1878 · Regular · Version 1.000 · 74 characters · MIT or SIL OFL 1.1**

[OTF](fonts/MacKellarBookSeries1878-Regular.otf) · [TTF](fonts/MacKellarBookSeries1878-Regular.ttf) · [WOFF2](web/MacKellarBookSeries1878-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "MacKellar Book Series 1878"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the original specimen

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** Both complete letter cases, ten figures and a separate complete small-cap alphabet appear in the original Book Series. The 1878 colour photography restores thin strokes missing from the 1885 scan. The specimens document Pica No. 11 and Small Pica No. 10 together.

**Reconstructed:** Digital advance spacing, scan-level alignment and scaling across two historically named bodies. The straight-key apostrophe maps to the original curved sort.

## Sources

1. [MacKellar, Smiths & Jordan, Eleventh Book, Book Series, printed p. 121, 1878 Library of Congress copy](https://archive.org/details/eleventhbookofsp00mack/page/n153/mode/1up) — Original United States foundry specimen, public domain by age. Native Internet Archive JP2. [Rights basis](https://archive.org/metadata/eleventhbookofsp00mack).
2. [MacKellar, Smiths & Jordan, Eleventh Book, Book Series, printed p. 121, 1885 Cornell University Library copy](https://archive.org/details/cu31924032183760/page/n195/mode/1up) — Original United States foundry specimen, public domain by age. Native Internet Archive JP2. [Rights basis](https://archive.org/metadata/cu31924032183760).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build mackellar-book-series-1878
python scripts/fontrevival.py check mackellar-book-series-1878
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph mackellar-book-series-1878 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
