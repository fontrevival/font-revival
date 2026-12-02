# Monkish 1884

A narrow heavy display face with chiseled shoulders, distinctive serifs and steep figures.

![Monkish 1884 specimen](specimens/preview.png)

**1884 · Regular · Version 1.000 · 63 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Monkish1884-Regular.otf) · [TTF](fonts/Monkish1884-Regular.ttf) · [WOFF2](web/Monkish1884-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Monkish 1884"`. Designed for display sizes.

## Design

**Designer:** William W. Jackson

**Foundry:** MacKellar, Smiths & Jordan Company, later American Type Founders Company

**Observed:** Both complete letter cases and ten figures witnessed in commercial settings and original patent D14,578.

**Reconstructed:** Digital word space, sidebearings and normalization across named specimen bodies.

## Sources

1. [William W. Jackson, U.S. Design Patent D14,578, January 29, 1884](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014578) — Public-domain historical United States design patent. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014578).
2. [William W. Jackson, U.S. Design Patent D14,578, January 29, 1884](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014578) — Public-domain historical United States design patent. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014578).
3. [ATF Collective Specimen (1896), Monkish, printed p. 437](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-20-publicdomain.pdf#page=21) — Original U.S. printing specimen in the public domain by age. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-20-publicdomain.pdf#page=21).
4. [MacKellar, Smiths & Jordan Eleventh Book (1885), Monkish, folio 376b](https://archive.org/details/cu31924032183760/page/n465/mode/1up) — Original U.S. printing specimen in the public domain by age. [Rights basis](https://archive.org/details/cu31924032183760/page/n465/mode/1up).
5. [Specimens of Modern Printing Types (1897), New York, Monkish, printed p. 311](https://archive.org/details/specimensofprint00amerrich/page/n379/mode/1up) — Original U.S. printing specimen in the public domain by age. [Rights basis](https://archive.org/details/specimensofprint00amerrich/page/n379/mode/1up).
6. [D14,578 K stem dropout, registered source preparation](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014578) — Public-domain historical United States design patent. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014578).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build monkish-1884
python scripts/fontrevival.py check monkish-1884
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph monkish-1884 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
