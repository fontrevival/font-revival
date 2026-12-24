# Grolier 1887

A sloping script by Herman Ihlenburg. Pointed bowls and sharply cut shoulders contrast with the round loops below the capitals. A long fine stroke trails from the lower arm of k.

![Grolier 1887 specimen](specimens/preview.png)

**1887 · Regular · Version 1.000 · 70 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Grolier1887-Regular.otf) · [TTF](fonts/Grolier1887-Regular.ttf) · [WOFF2](web/Grolier1887-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Grolier 1887"`. Designed for display sizes.

## Design

**Designer:** Herman Ihlenburg

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** The 1892 settings show the pointed o, the looped capitals and the œ of Manœuvring. Other trade books supply F J L O W, j z and the figures 1 2 5. The signed design sheet supplies Q V X Y Z, q and the remaining figures.

**Reconstructed:** The fine turns on Q V X Y Z and q, the terminals of 3 4 6 7 8 9 0 and the thickness of their strokes interpret a coarse impression with the help of the larger printed letters. Bearings, kerning and the choice of w after a space are modern settings.

## Sources

1. [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n56, printed page 52](https://archive.org/details/specimensofprint00mackrich/page/n56/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
2. [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n57, printed page 53](https://archive.org/details/specimensofprint00mackrich/page/n57/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
3. [John Ryan Foundry, Baltimore, 1894, archive n220, printed page 214](https://archive.org/details/lateststandardfa00ryan/page/n220/mode/1up) — United States publication of 1894. Public domain by age. [Rights basis](https://archive.org/details/lateststandardfa00ryan).
4. [American Type Founders Company, Specimens of Type, 1896, part 15, printed page 274, PDF page 15](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-15-publicdomain.pdf#page=15) — United States public domain printing of 1896. The reference is a photograph of an original specimen page in the Garland facsimile. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-15-publicdomain.pdf).
5. [American Type Founders Company, A Desk Book of Printing Types, 1898, archive n556, printed page 566](https://archive.org/details/deskbookofprinti00amer/page/n556/mode/1up) — United States publication of 1898. Public domain by age. [Rights basis](https://archive.org/details/deskbookofprinti00amer).
6. [Herman Ihlenburg, Design for a Font of Printing-Type, United States design patent 17,346, May 17, 1887, drawing and specification](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D017346) — United States design patent drawing published in the nineteenth century. Public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D017346).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build grolier-1887
python scripts/fontrevival.py check grolier-1887
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph grolier-1887 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
