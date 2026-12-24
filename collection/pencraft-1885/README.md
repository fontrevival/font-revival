# Pencraft 1885

A backhand with heavy horizontal strokes and fine uprights. The short o turns in on itself. A sweep runs under Q, and the foot of x curls below the line.

![Pencraft 1885 specimen](specimens/preview.png)

**1885 · Regular · Version 1.000 · 71 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Pencraft1885-Regular.otf) · [TTF](fonts/Pencraft1885-Regular.ttf) · [WOFF2](web/Pencraft1885-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Pencraft 1885"`. Designed for display sizes.

## Design

**Designer:** Herman Ihlenburg

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** Philadelphia shows two alphabets of lowercase sharing the same capitals. The larger lowercase appears with a complete alphabet line in the Government Printing Office book of 1897. The Pacific Coast book shows two long forms of h. The signed drawing supplies Q, V, X, Y and Z.

**Reconstructed:** Hairlines broken in the small signed drawing follow the larger letters of the same design. The curve of Q follows O. The upper left and lower right curls of Z follow faint arcs in the drawing. The spacing, pair adjustments and optional swash settings are editorial.

## Sources

1. [Herman Ihlenburg, Design for Type, United States design patent 16,294, September 29, 1885, drawing and specification](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D016294) — United States design patent drawing published in the nineteenth century. Public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D016294).
2. [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n60, printed page 56](https://archive.org/details/specimensofprint00mackrich/page/n60/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
3. [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n61, printed page 57](https://archive.org/details/specimensofprint00mackrich/page/n61/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
4. [Palmer & Rey, Third Revised Specimen Book, San Francisco, 1887, archive n158, printed page 148](https://archive.org/details/thirdrevisedspec00palmrich/page/n158/mode/1up) — United States publication of 1887. Public domain by age. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
5. [American Type Founders Company, Specimens of Type, 1896, part 15, printed page 275, PDF page 16](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-15-publicdomain.pdf#page=16) — United States public domain printing of 1896. The reference is a photograph of an original specimen page in the Garland facsimile. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-15-publicdomain.pdf).
6. [American Type Founders Company, Pacific Coast Blue Book, San Francisco, 1896, archive n526, printed page 522](https://archive.org/details/pacificcoastblue00amerrich/page/n526/mode/1up) — United States publication of 1896. Public domain by age. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).
7. [United States Government Printing Office, Specimens of the Job Division Type, 1897, archive n127, printed page 59](https://archive.org/details/specimensofjobdi00unit/page/n127/mode/1up) — United States Government Printing Office publication of 1897. Public domain. [Rights basis](https://archive.org/details/specimensofjobdi00unit).
8. [United States Government Printing Office, Specimens of Job Room Type, 1904, archive n116, printed page 100](https://archive.org/details/123459_1904/page/n116/mode/1up) — United States Government Printing Office publication of 1904. Public domain. [Rights basis](https://archive.org/details/123459_1904).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build pencraft-1885
python scripts/fontrevival.py check pencraft-1885
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph pencraft-1885 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
