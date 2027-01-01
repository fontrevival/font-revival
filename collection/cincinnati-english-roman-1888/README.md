# Cincinnati English Roman 1888

A compact book roman with a looped Q, a curled foot on the R and separately cut small capitals.

![Cincinnati English Roman 1888 specimen](specimens/preview.png)

**1888 · Regular · Version 1.001 · 82 characters · MIT or SIL OFL 1.1**

[OTF](fonts/CincinnatiEnglishRoman1888-Regular.otf) · [TTF](fonts/CincinnatiEnglishRoman1888-Regular.ttf) · [WOFF2](web/CincinnatiEnglishRoman1888-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Cincinnati English Roman 1888"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the foundry specimen

**Foundry:** Cincinnati Type Foundry

**Observed:** The English and Three-Line Nonpareil settings on Cincinnati page 17 of 1888 supply the complete alphabets. Compare Cincinnati page 14 of 1882 and the Scotch-Face settings in the MacKellar, Smiths & Jordan books of 1876, 1878 and 1892. Great Primer on page 150 of 1892 preserves the thin strokes of the letters and figures.

**Reconstructed:** All characters follow printed forms. Fine strokes, some joins, diagonals and small marks are fitted to the impressions listed in the inventory. The space, assignment of straight quotes, alignment, side bearings, common figure advance and kerning are editorial.

## Sources

1. [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 55, printed page 17.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=55) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
2. [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 55, Google PDF page 56, image 405, printed page 17.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=55) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
3. [Compact Book of Specimens, twentieth issue, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n134, printed page 150](https://archive.org/details/specimensofprint00mackrich/page/n134/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
4. [Cincinnati Type Foundry, Fifteenth Book of Specimens, Compact Edition, 1882, archive n44, printed page 14](https://archive.org/details/fifteenthbookofs00cincrich/page/n44/mode/1up) — United States publication of 1882. Public domain by age. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).
5. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n145, printed page 116](https://archive.org/details/eleventhbookofsp00mack/page/n145/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
6. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n143, printed page 115](https://archive.org/details/eleventhbookofsp00mack/page/n143/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
7. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n141, printed page 114](https://archive.org/details/eleventhbookofsp00mack/page/n141/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
8. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n137, printed page 112](https://archive.org/details/eleventhbookofsp00mack/page/n137/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
9. [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n93, printed page 61](https://archive.org/details/printershandyboo00mack/page/n93/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
10. [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n89, printed page 59](https://archive.org/details/printershandyboo00mack/page/n89/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
11. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n133, printed page 110](https://archive.org/details/eleventhbookofsp00mack/page/n133/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build cincinnati-english-roman-1888
python scripts/fontrevival.py check cincinnati-english-roman-1888
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph cincinnati-english-roman-1888 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
