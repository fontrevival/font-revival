# Ryan Roman No. 11 1894

A high-contrast text Roman with narrow lowercase proportions and lining figures.

![Ryan Roman No. 11 1894 specimen](specimens/preview.png)

**1894 · Regular · Version 1.001 · 71 characters · MIT or SIL OFL 1.1**

[OTF](fonts/RyanRomanNo11-1894-Regular.otf) · [TTF](fonts/RyanRomanNo11-1894-Regular.ttf) · [WOFF2](web/RyanRomanNo11-1894-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Ryan Roman No. 11 1894"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the consulted specimen

**Foundry:** John Ryan Foundry, Baltimore

**Observed:** The Ryan Long Primer on page 34 supplies the small capitals. The matching Philadelphia Lightface settings preserve the full Y and give a clearer reading of both cases and the figures. The small-cap W comes from the 1878 Pica and the lowercase x from dexterous in the 1876 Handy Book.

**Reconstructed:** Letter shapes and punctuation follow the printed examples. The restored right arm gives capital Y a wider advance. The two apostrophes share a drawing. Scale, baseline and spacing are editorial.

## Sources

1. [John Ryan Foundry, Latest and Standard Faces in Type (1894), printed p. 34, Long Primer No. 11](https://archive.org/details/lateststandardfa00ryan/page/n40/mode/1up) — 1894 United States publication, public domain by age. Original Internet Archive JP2 member. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
2. [John Ryan Foundry, Latest and Standard Faces in Type (1894), printed p. 27, Nonpareil No. 11](https://archive.org/details/lateststandardfa00ryan/page/n33/mode/1up) — 1894 United States publication, public domain by age. Original Internet Archive JP2 member. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
3. [John Ryan Foundry, Latest and Standard Faces in Type (1894), printed p. 30, Minion No. 11](https://archive.org/details/lateststandardfa00ryan/page/n36/mode/1up) — 1894 United States publication, public domain by age. Original Internet Archive JP2 member. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
4. [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n79, printed page 52](https://archive.org/details/printershandyboo00mack/page/n79/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
5. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n125, printed page 103](https://archive.org/details/eleventhbookofsp00mack/page/n125/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
6. [Compact Book of Specimens, twentieth issue, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n124, printed page 140](https://archive.org/details/specimensofprint00mackrich/page/n124/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
7. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n123, printed page 102](https://archive.org/details/eleventhbookofsp00mack/page/n123/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
8. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n121, printed page 101](https://archive.org/details/eleventhbookofsp00mack/page/n121/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build ryan-roman-no11-1894
python scripts/fontrevival.py check ryan-roman-no11-1894
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph ryan-roman-no11-1894 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
