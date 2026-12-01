# MacKellar Mortised No. 2 1884

Mortised capitals with curled hairlines, beaded terminals and an open right side for inserting a line of smaller type.

![MacKellar Mortised No. 2 1884 specimen](specimens/preview.png)

**1884 · Regular · Version 1.000 · 27 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/MacKellarMortisedNo21884-Regular.otf) · [TTF](fonts/MacKellarMortisedNo21884-Regular.ttf) · [WOFF2](web/MacKellarMortisedNo21884-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "MacKellar Mortised No. 2 1884"`. Designed for display sizes.

## Design

**Designer:** Herman Ihlenburg

**Foundry:** The MacKellar, Smiths & Jordan Co., Philadelphia

**Observed:** The 1884 patent shows all 26 inclined and upright mortised initials. The 1892 and 1896 specimens print the engraved face at 48 points and demonstrate its mortise with inset types and separately numbered extensions.

**Reconstructed:** The word space and sidebearings are editorial. A common cap height relates the three sources while retaining the engraved curves, overshoots and Q tail.

## Sources

1. [Herman Ihlenburg, Design for Printing-Type, United States design patent 15,557, November 18, 1884, drawing on sheet 1 and specification on sheet 2.](https://patentimages.storage.googleapis.com/9f/af/07/604bd94ab4dcc6/USD15557.pdf) — United States design patent issued in 1884, public domain. The accompanying native drawing was extracted directly from the patent PDF. [Rights basis](https://patents.google.com/patent/USD15557S/en).
2. [The MacKellar, Smiths & Jordan Co., Specimens of Printing Types, Philadelphia, 1892, printed p. 481, archive leaf 389.](https://archive.org/details/specimensofprint00mackrich/page/n389/mode/1up) — United States publication of 1892, public domain by age. Digitized University of California Libraries copy. [Rights basis](https://archive.org/metadata/specimensofprint00mackrich).
3. [American Type Founders Company, Specimens of Type, Philadelphia, 1896, printed p. 708, historical part 30, PDF page 4.](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-30-initials-publicdomain.pdf#page=4) — United States publication of 1896, public domain by age. Historical plate in the Garland facsimile digitized by CircuitousRoot. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build mackellar-mortised-no-2-1884
python scripts/fontrevival.py check mackellar-mortised-no-2-1884
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph mackellar-mortised-no-2-1884 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
