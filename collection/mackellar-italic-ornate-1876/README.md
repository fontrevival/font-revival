# MacKellar Italic Ornate 1876

A sloping display face with long loops below the capitals and compact lowercase letters with slab serifs.

![MacKellar Italic Ornate 1876 specimen](specimens/preview.png)

**1876 · Regular · Version 1.000 · 71 characters · MIT or SIL OFL 1.1**

[OTF](fonts/MacKellarItalicOrnate1876-Regular.otf) · [TTF](fonts/MacKellarItalicOrnate1876-Regular.ttf) · [WOFF2](web/MacKellarItalicOrnate1876-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "MacKellar Italic Ornate 1876"`. Designed for display sizes.

## Design

**Designer:** Richard Smith

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** Page 171 of the Handy Book sets Italic Ornate in six sizes. Each capital has its own flourish. The printed patent ribbon dates the design to February 3, 1874. A small diagonal word for “and” appears among the figures and in the text.

**Reconstructed:** I compared the six sizes in five books. Richard Smith’s patent supplies X, Z, j, the dollar sign and the ampersand. I redrew their fine strokes through the speckling of the patent drawing. I levelled each line, matched the slope of the stems and spaced the flourishes in pairs.

## Sources

1. [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n249, printed page 171](https://archive.org/details/printershandyboo00mack/page/n249/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
2. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n339, printed page 324](https://archive.org/details/eleventhbookofsp00mack/page/n339/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
3. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n397, printed page 324](https://archive.org/details/cu31924032183760/page/n397/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
4. [Compact Book of Specimens, twentieth issue, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n297, printed page 349](https://archive.org/details/specimensofprint00mackrich/page/n297/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
5. [American Type Founders Company, Specimens of Type, 1896, part 12, printed page 192, PDF page 6](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-12-display-publicdomain.pdf#page=6) — United States public domain printing of 1896. The reference reproduces an original specimen page from the Garland facsimile. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-12-display-publicdomain.pdf).
6. [United States design patent D007154, Richard Smith, 1874-02-03, drawing](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D007154) — Historical United States patent drawing published in 1874. Public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D007154).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build mackellar-italic-ornate-1876
python scripts/fontrevival.py check mackellar-italic-ornate-1876
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph mackellar-italic-ornate-1876 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
