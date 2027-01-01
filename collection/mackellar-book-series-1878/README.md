# MacKellar Book Series 1878

The foundry’s Sixth Uniform Series Roman, with bracketed serifs, a small curled Q tail and original lining figures.

![MacKellar Book Series 1878 specimen](specimens/preview.png)

**1878 · Regular · Version 1.001 · 81 characters · MIT or SIL OFL 1.1**

[OTF](fonts/MacKellarBookSeries1878-Regular.otf) · [TTF](fonts/MacKellarBookSeries1878-Regular.ttf) · [WOFF2](web/MacKellarBookSeries1878-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "MacKellar Book Series 1878"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the original specimen

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** The Sixth Uniform Series appears in the 1876 Handy Book, the 1878 and 1885 Eleventh Books and the 1892 Compact Book. On page 148 of the Compact Book, Pica No. 11 shows a complete Roman capital line, including X, Y and Z, and the ten figures. The Handy Book supplies x in “dexterous”. The small capitals come from page 68 of the Handy Book and page 121 of the 1878 Eleventh Book.

**Reconstructed:** The fine strokes of x, æ, the fl ligature, nine small capitals, the ampersand, dollar sign, parentheses, dashes, full stop and colon are fitted to printed examples. The two keyboard quotes share the corresponding right quotation marks. Digital scale, spacing and alignment are editorial.

## Sources

1. [MacKellar, Smiths & Jordan, Eleventh Book, Book Series, printed p. 121, 1878 Library of Congress copy](https://archive.org/details/eleventhbookofsp00mack/page/n153/mode/1up) — Original United States foundry specimen, public domain by age. Native Internet Archive JP2. [Rights basis](https://archive.org/metadata/eleventhbookofsp00mack).
2. [MacKellar, Smiths & Jordan, Eleventh Book, Book Series, printed p. 121, 1885 Cornell University Library copy](https://archive.org/details/cu31924032183760/page/n195/mode/1up) — Original United States foundry specimen, public domain by age. Native Internet Archive JP2. [Rights basis](https://archive.org/metadata/cu31924032183760).
3. [Compact Book of Specimens, twentieth issue, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n121, printed page 137](https://archive.org/details/specimensofprint00mackrich/page/n121/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
4. [Compact Book of Specimens, twentieth issue, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n132, printed page 148](https://archive.org/details/specimensofprint00mackrich/page/n132/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
5. [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n101, printed page 65](https://archive.org/details/printershandyboo00mack/page/n101/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
6. [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n105, printed page 68](https://archive.org/details/printershandyboo00mack/page/n105/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
7. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n151, printed page 120](https://archive.org/details/eleventhbookofsp00mack/page/n151/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).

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
