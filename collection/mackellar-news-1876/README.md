# MacKellar News 1876

A compact newspaper Roman with short descenders, a looped Q and figures that stand a little below the capitals.

![MacKellar News 1876 specimen](specimens/preview.png)

**1876 · Regular · Version 1.000 · 82 characters · MIT or SIL OFL 1.1**

[OTF](fonts/MacKellarNews1876-Regular.otf) · [TTF](fonts/MacKellarNews1876-Regular.ttf) · [WOFF2](web/MacKellarNews1876-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "MacKellar News 1876"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the specimens

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** The Handy Book calls News the Ninth Uniform Series. On pages 79 to 81 the Agate, Minion and Bourgeois supply different details of the same face. The 1878 Eleventh Book adds a complete line of small capitals. The 1892 Compact Book sets the Bourgeois with both alphabets and all ten figures.

**Reconstructed:** The ink of each selected impression supplies the design. Fine strokes and corners obscured by the printed ink are fitted to the surviving examples. Digital proportions, alignment, spacing and kerning are editorial.

## Sources

1. [Compact Book of Specimens, twentieth issue, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n115, printed page 131](https://archive.org/details/specimensofprint00mackrich/page/n115/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
2. [Compact Book of Specimens, twentieth issue, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n120, printed page 136](https://archive.org/details/specimensofprint00mackrich/page/n120/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
3. [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n125, printed page 79](https://archive.org/details/printershandyboo00mack/page/n125/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
4. [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n127, printed page 80](https://archive.org/details/printershandyboo00mack/page/n127/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
5. [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n129, printed page 81](https://archive.org/details/printershandyboo00mack/page/n129/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
6. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n171, printed page 132](https://archive.org/details/eleventhbookofsp00mack/page/n171/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build mackellar-news-1876
python scripts/fontrevival.py check mackellar-news-1876
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph mackellar-news-1876 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
