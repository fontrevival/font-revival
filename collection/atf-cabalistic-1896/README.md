# ATF Cabalistic 1896

Cabalistic capitals use half-uncial shapes, strong contrast and low extending hooks.

![ATF Cabalistic 1896 specimen](specimens/preview.png)

**1896 · Regular · Version 1.000 · 37 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/ATFCabalistic1896-Regular.otf) · [TTF](fonts/ATFCabalistic1896-Regular.ttf) · [WOFF2](web/ATFCabalistic1896-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "ATF Cabalistic 1896"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the specimen

**Foundry:** MacKellar, Smiths & Jordan Foundry, shown by American Type Founders Company

**Observed:** Complete historical capitals and ten figures. Cleaner original X, Z and the figure row come from the New York specimen.

**Reconstructed:** Proportional spacing, space and overall baseline alignment.

## Sources

1. [ATF Collective Specimen Book (1896), Cabalistic Series, printed p. 395, part 18 PDF p. 16](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-18-publicdomain.pdf#page=16) — Original 1896 United States specimen, public domain by age. Native image from the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
2. [ATF Specimens of Printing Types, New York (1897), Cabalistic, printed p. 316, archive leaf 384](https://archive.org/details/specimensofprint00amerrich/page/n384/mode/1up) — Original 1897 United States specimen, public domain by age. Original native JP2 scan. [Rights basis](https://archive.org/metadata/specimensofprint00amerrich).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build atf-cabalistic-1896
python scripts/fontrevival.py check atf-cabalistic-1896
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph atf-cabalistic-1896 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
