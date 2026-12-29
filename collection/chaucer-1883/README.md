# Chaucer 1883

A display face with coiled terminals and angular bowls. The first point of the broad W descends well below the second. A tall pointed s shelters a small spiral.

![Chaucer 1883 specimen](specimens/preview.png)

**1883 · Regular · Version 1.000 · 68 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Chaucer1883-Regular.otf) · [TTF](fonts/Chaucer1883-Regular.ttf) · [WOFF2](web/Chaucer1883-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Chaucer 1883"`. Designed for display sizes.

## Design

**Designer:** Herman Ihlenburg

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** The name comes from the specimen books. Ihlenburg’s signed drawing shows the same asymmetric W, the two forms of S and five joined pairs. It supplies K, Q, V, X, Y, Z, j, 4 and 7. The longer rules follow the settings of To Captain Jack Tar, Antique Furniture and the Marlinespike story.

**Reconstructed:** The small patent impression breaks in places, particularly in the curl of j. The joins, weights and fine tips follow larger impressions of related strokes. The spacing, kerning and OpenType choices are editorial.

## Sources

1. [Herman Ihlenburg, Design for Type, United States design patent 13,950, May 29, 1883, drawing and specification](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D013950) — United States design patent drawing published in the nineteenth century. Public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D013950).
2. [John Ryan Foundry, Baltimore, 1894, archive n219, printed page 213](https://archive.org/details/lateststandardfa00ryan/page/n219/mode/1up) — United States publication of 1894. Public domain by age. [Rights basis](https://archive.org/details/lateststandardfa00ryan).
3. [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n62, printed page 58](https://archive.org/details/specimensofprint00mackrich/page/n62/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
4. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n93, printed page 62c](https://archive.org/details/cu31924032183760/page/n93/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
5. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n97, printed page 62e](https://archive.org/details/cu31924032183760/page/n97/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
6. [American Type Founders Company, Specimens of Type, 1896, part 15, printed page 276, PDF page 17](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-15-publicdomain.pdf#page=17) — United States public domain printing of 1896. The reference is a photograph of an original specimen page in the Garland facsimile. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-15-publicdomain.pdf).
7. [American Type Founders Company, Specimens of Printing Types, New York, 1897, archive n100, printed page 70](https://archive.org/details/specimensofprint00amerrich/page/n100/mode/1up) — United States publication of 1897. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00amerrich).
8. [American Type Founders Company, Handy Specimen Book, Cornell University copy, 1897, archive n319, printed page 300](https://archive.org/details/cu31924014559730/page/n319/mode/1up) — United States publication of 1897. Public domain by age. [Rights basis](https://archive.org/details/cu31924014559730).
9. [American Type Founders Company, A Desk Book of Printing Types, 1898, archive n550, printed page 560](https://archive.org/details/deskbookofprinti00amer/page/n550/mode/1up) — United States publication of 1898. Public domain by age. [Rights basis](https://archive.org/details/deskbookofprinti00amer).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build chaucer-1883
python scripts/fontrevival.py check chaucer-1883
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph chaucer-1883 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
