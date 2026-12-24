# Bijou 1883

An upright display face by Herman Ihlenburg. Paired diagonal strokes cross the small bowls. Fine spiral ends, unusually tall v and w and the sweeping legs on m and n give the lines a lively rhythm.

![Bijou 1883 specimen](specimens/preview.png)

**1883 · Regular · Version 1.000 · 73 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Bijou1883-Regular.otf) · [TTF](fonts/Bijou1883-Regular.ttf) · [WOFF2](web/Bijou1883-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Bijou 1883"`. Designed for display sizes.

## Design

**Designer:** Herman Ihlenburg

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** Four specimen books show both shapes of A and M, the double bars, the œ in phœnix, the curled 7, the interword dot and the eight-ray separator. The patent drawing supplies J K Q X Y Z and q, completing the alphabet.

**Reconstructed:** The pale patent impression loses some fine strokes. The turns of J Q X Y, the knee of K, the central lines of Z and the shading across q follow the drawing, the written specification and details on related letters. The fitted bars, joins, stroke weights and spacing interpret several sizes together.

## Sources

1. [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n55, printed page 51](https://archive.org/details/specimensofprint00mackrich/page/n55/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
2. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n91, printed page 62b](https://archive.org/details/cu31924032183760/page/n91/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
3. [John Ryan Foundry, Baltimore, 1894, archive n217, printed page 211](https://archive.org/details/lateststandardfa00ryan/page/n217/mode/1up) — United States publication of 1894. Public domain by age. [Rights basis](https://archive.org/details/lateststandardfa00ryan).
4. [American Type Founders Company, Specimens of Type, 1896, part 15, printed page 253, PDF page 2](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-15-publicdomain.pdf#page=2) — United States public domain printing of 1896. The reference is a photograph of an original specimen page in the Garland facsimile. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-15-publicdomain.pdf).
5. [Herman Ihlenburg, Design for a Font of Printing-Type, United States design patent 13,923, May 22, 1883, drawing and specification](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D013923) — United States design patent drawing published in the nineteenth century. Public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D013923).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build bijou-1883
python scripts/fontrevival.py check bijou-1883
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph bijou-1883 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
