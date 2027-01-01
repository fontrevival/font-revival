# MacKellar Lining Antique 1892

A light slab serif for capitals and figures. The Q loops inside the bowl and the leg of the R turns up in a narrow hook.

![MacKellar Lining Antique 1892 specimen](specimens/preview.png)

**1892 · Regular · Version 1.000 · 37 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/MacKellarLiningAntique1892-Regular.otf) · [TTF](fonts/MacKellarLiningAntique1892-Regular.ttf) · [WOFF2](web/MacKellarLiningAntique1892-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "MacKellar Lining Antique 1892"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the specimens

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** Page 189 of the Philadelphia Compact Book shows Lining Antique in decreasing sizes of H and increasing sizes of N. The American Type Founders Company calls the display series No. 40. Cabinet 2 of the Government Printing Office Census Division book gives the full alphabet and a row of figures on page 9.

**Reconstructed:** Each outline follows a printed model. I levelled the lines, fitted the width and weight to the display sizes and gave the figures equal advances. Spacing and kerning are editorial.

## Sources

1. [Compact Book of Specimens, twentieth issue, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n175, printed page 189](https://archive.org/details/specimensofprint00mackrich/page/n175/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
2. [American Type Founders Company, Specimens of Type, 1896, part 9, printed page 150, PDF page 38](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-09-publicdomain.pdf#page=38) — United States public domain printing of 1896. The reference reproduces an original specimen page from the Garland facsimile. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-09-publicdomain.pdf).
3. [American Type Founders Company, Pacific Coast Blue Book, San Francisco, 1896, archive n252, printed page 248](https://archive.org/details/pacificcoastblue00amerrich/page/n252/mode/1up) — United States publication of 1896. Public domain by age. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).
4. [American Type Founders Company, Specimens of Type, Borders, Ornaments, Brass Rules and Cuts, Brigham Young University copy, 1897, archive n210, printed page 208](https://archive.org/details/specimensoftypeb00amer/page/n210/mode/1up) — United States publication of 1897. Public domain by age. [Rights basis](https://archive.org/details/specimensoftypeb00amer).
5. [American Type Founders Company, Desk Book of Type Specimens, 1900, University of Michigan copy, printed page 561, PDF page 615](https://archive.org/download/ATF1900DeskBook/atf-1900-desk-book-google-hathi-mich-mdp-39015001988578.pdf#page=615) — United States publication of 1900. Public domain by age. [Rights basis](https://archive.org/details/ATF1900DeskBook).
6. [United States Government Printing Office, Specimens of Type Faces, Brass, Rule, etc., 1900, archive n19, printed page 9](https://archive.org/details/specimensoftypef00unit_0/page/n19/mode/1up) — United States Government Printing Office publication of 1900. Public domain. [Rights basis](https://archive.org/details/specimensoftypef00unit_0).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build mackellar-lining-antique-1892
python scripts/fontrevival.py check mackellar-lining-antique-1892
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph mackellar-lining-antique-1892 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
