# Circular Black 1883

A blackletter with fine upright rules running through the capitals. Short waves decorate the bowls. A loop sweeps beneath the h and the x ends in a dot.

![Circular Black 1883 specimen](specimens/preview.png)

**1883 · Regular · Version 1.000 · 74 characters · MIT or SIL OFL 1.1**

[OTF](fonts/CircularBlack1883-Regular.otf) · [TTF](fonts/CircularBlack1883-Regular.ttf) · [WOFF2](web/CircularBlack1883-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Circular Black 1883"`. Designed for display sizes.

## Design

**Designer:** Herman Ihlenburg

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** The Philadelphia examples show the tall initials, short body, two dot ornaments and the double stroke in the dollar. The 1896 book shows æ and œ, the doubled hyphen and the loop of x. Uriah and quality in the Desk Book give U and q. The signed drawing supplies K, Q, X, Z, j and z.

**Reconstructed:** Fine strokes faint in the small drawing follow the weight and direction of the larger impressions. The rule in Q follows the patent description. The two dots of i and j share a drawing, as do the apostrophe keys. Spacing and kerning are editorial.

## Sources

1. [Herman Ihlenburg, Design for a Font of Printing-Type, United States design patent 13,848, April 10, 1883, drawing and specification](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D013848) — United States design patent drawing published in the nineteenth century. Public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D013848).
2. [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n59, printed page 55](https://archive.org/details/specimensofprint00mackrich/page/n59/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
3. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n97, printed page 62e](https://archive.org/details/cu31924032183760/page/n97/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
4. [American Type Founders Company, Specimens of Type, 1896, part 15, printed page 278, PDF page 19](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-15-publicdomain.pdf#page=19) — United States public domain printing of 1896. The reference is a photograph of an original specimen page in the Garland facsimile. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-15-publicdomain.pdf).
5. [American Type Founders Company, A Desk Book of Printing Types, 1898, archive n553, printed page 563](https://archive.org/details/deskbookofprinti00amer/page/n553/mode/1up) — United States publication of 1898. Public domain by age. [Rights basis](https://archive.org/details/deskbookofprinti00amer).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build circular-black-1883
python scripts/fontrevival.py check circular-black-1883
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph circular-black-1883 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
