# MacKellar French Clarendon Italic 1876

A narrow italic with heavy horizontal serifs, tall shoulders and a low hook under the Q.

![MacKellar French Clarendon Italic 1876 specimen](specimens/preview.png)

**1876 · Regular · Version 1.000 · 68 characters · MIT or SIL OFL 1.1**

[OTF](fonts/MacKellarFrenchClarendonItalic1876-Regular.otf) · [TTF](fonts/MacKellarFrenchClarendonItalic1876-Regular.ttf) · [WOFF2](web/MacKellarFrenchClarendonItalic1876-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "MacKellar French Clarendon Italic 1876"`. Designed for display sizes.

## Design

**Designer:** Peter A. Jordan

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** The Handy Book prints a series of summer lectures on page 178. The ribbon bears the date March 30, 1875. Peter A. Jordan’s patent of that date shows both alphabets, the figures and the words Special and Pleading.

**Reconstructed:** I levelled the printed lines and drew the sloping letters at a common angle. I used the patent drawing for V and j, filling small breaks in the scan. The fi and ffi ligatures follow Pocketfilling and Officeholder. Spacing and kerning are new.

## Sources

1. [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n261, printed page 178](https://archive.org/details/printershandyboo00mack/page/n261/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
2. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n337, printed page 322](https://archive.org/details/eleventhbookofsp00mack/page/n337/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
3. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n395, printed page 322](https://archive.org/details/cu31924032183760/page/n395/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
4. [Compact Book of Specimens, twentieth issue, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n297, printed page 349](https://archive.org/details/specimensofprint00mackrich/page/n297/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
5. [American Type Founders Company, Specimens of Type, 1896, part 12, printed page 192, PDF page 6](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-12-display-publicdomain.pdf#page=6) — United States public domain printing of 1896. The reference reproduces an original specimen page from the Garland facsimile. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-12-display-publicdomain.pdf).
6. [United States design patent D008245, Peter A. Jordan, 1875-03-30, drawing](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D008245) — Historical United States patent drawing published in 1875. Public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D008245).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build mackellar-french-clarendon-italic-1876
python scripts/fontrevival.py check mackellar-french-clarendon-italic-1876
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph mackellar-french-clarendon-italic-1876 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
