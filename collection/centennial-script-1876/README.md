# Centennial Script 1876

Peter A. Jordan’s sloping pen script with high hairline joins, pointed bowls and descending figures. Three looped full stops and a flourished comma can close a line.

![Centennial Script 1876 specimen](specimens/preview.png)

**1876 · Regular · Version 1.000 · 71 characters · MIT or SIL OFL 1.1**

[OTF](fonts/CentennialScript1876-Regular.otf) · [TTF](fonts/CentennialScript1876-Regular.ttf) · [WOFF2](web/CentennialScript1876-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Centennial Script 1876"`. Designed for display sizes.

## Design

**Designer:** Peter A. Jordan

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** The five specimen books supply 42 ordinary letters, all ten figures and six punctuation marks or signs. Jordan’s patent shows both alphabets, the figures, the dollar sign and the pound sign. The 1876 Handy Book prints the four flourished endings.

**Reconstructed:** Fine breaks in the impressions are bridged. For F J N Q R X Y Z j z the ordinary forms follow the patent. Compare the engraved initials for the course of the capital hairlines. The meeting points of adjoining letters, stroke weights across sizes and spacing are fitted for digital use.

## Sources

1. [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n54, printed page 50b](https://archive.org/details/specimensofprint00mackrich/page/n54/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
2. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n103, printed page 64](https://archive.org/details/cu31924032183760/page/n103/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
3. [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n45, printed page 39](https://archive.org/details/printershandyboo00mack/page/n45/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
4. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n71, printed page 64](https://archive.org/details/eleventhbookofsp00mack/page/n71/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
5. [American Type Founders Company, Specimens of Type, 1896, part 13, printed page 237, PDF page 27](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-13-script-publicdomain.pdf#page=27) — United States public domain printing of 1896. The reference is a photograph of an original specimen page in the Garland facsimile. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-13-script-publicdomain.pdf).
6. [Peter A. Jordan, Design for a Font of Printing-Type, United States design patent 8,420, June 22, 1875](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D008420) — United States design patent published in 1875. Public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D008420).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build centennial-script-1876
python scripts/fontrevival.py check centennial-script-1876
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph centennial-script-1876 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
