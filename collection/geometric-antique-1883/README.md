# Geometric Antique 1883

Heavy square slab serifs and angular counters from the Central and Boston foundries.

![Geometric Antique 1883 specimen](specimens/preview.png)

**1883 · Regular · Version 1.000 · 79 characters · MIT or SIL OFL 1.1**

[OTF](fonts/GeometricAntique1883-Regular.otf) · [TTF](fonts/GeometricAntique1883-Regular.ttf) · [WOFF2](web/GeometricAntique1883-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Geometric Antique 1883"`. Designed for display sizes.

## Design

**Designer:** James A. St. John (named patentee)

**Foundry:** Central Type Foundry

**Observed:** A–Z, a–z, ten figures, Æ Œ æ œ ä ö ü and & . , ; : ! - ? $ each have a directly preserved impression. The 1883 patent provides rare forms absent from the condition-matched foundry sample settings.

**Reconstructed:** Spacing, point-size harmonization, and the space width are editorial. Scan blemishes and measured page lean were corrected. All encoded printed forms have direct sources.

## Sources

1. [James A. St. John, U.S. design patent D13,556 (1883), alphabet plate](https://patents.google.com/patent/USD13556S/en) — United States patent illustration published in 1883. Public domain in the United States. [Rights basis](https://patents.google.com/patent/USD13556S/en).
2. [Boston Type Foundry, Specimen Book (1889), printed p. 157](https://archive.org/details/specimenbookfrom00unse/page/n163/mode/1up) — 1889 United States publication in the public domain. Library of Congress copy, Internet Archive digitization. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
3. [Central and Boston Type Foundries, Popular Designs for Artistic Printers (1892), unnumbered leaf 104](https://archive.org/details/CentralBoston1892Specimen/page/n104/mode/1up) — 1892 United States publication in the public domain. University of Michigan copy, Google Books and HathiTrust digitization. [Rights basis](https://archive.org/metadata/CentralBoston1892Specimen).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build geometric-antique-1883
python scripts/fontrevival.py check geometric-antique-1883
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph geometric-antique-1883 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
