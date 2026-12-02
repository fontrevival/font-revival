# Knobby 1884

A compact ornamental display face with knotted pen strokes, narrow counters and rounded figure tips.

![Knobby 1884 specimen](specimens/preview.png)

**1884 · Regular · Version 1.000 · 64 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Knobby1884-Regular.otf) · [TTF](fonts/Knobby1884-Regular.ttf) · [WOFF2](web/Knobby1884-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Knobby 1884"`. Designed for display sizes.

## Design

**Designer:** Charles H. Beeler, Jr.

**Foundry:** MacKellar, Smiths & Jordan Company, later American Type Founders Company

**Observed:** Both complete letter cases and ten figures witnessed in commercial settings and original patent D14,564. Additional original sorts: ’.

**Reconstructed:** Digital word space, sidebearings and normalization across named specimen bodies.

## Sources

1. [Charles H. Beeler, Jr., U.S. Design Patent D14,564, January 29, 1884](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014564) — Public-domain historical United States design patent. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014564).
2. [Charles H. Beeler, Jr., U.S. Design Patent D14,564, January 29, 1884](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014564) — Public-domain historical United States design patent. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014564).
3. [ATF Collective Specimen (1896), Knobby, printed p. 393](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-18-publicdomain.pdf#page=14) — Original U.S. printing specimen in the public domain by age. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-18-publicdomain.pdf#page=14).
4. [MacKellar, Smiths & Jordan Eleventh Book (1885), Knobby, folio 375a](https://archive.org/details/cu31924032183760/page/n457/mode/1up) — Original U.S. printing specimen in the public domain by age. [Rights basis](https://archive.org/details/cu31924032183760/page/n457/mode/1up).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build knobby-1884
python scripts/fontrevival.py check knobby-1884
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph knobby-1884 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
