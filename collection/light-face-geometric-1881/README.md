# Light Face Geometric 1881

Broad square-countered capitals and lowercase with light, angular metal-cut strokes.

![Light Face Geometric 1881 specimen](specimens/preview.png)

**1881 · Regular · Version 1.000 · 78 characters · MIT or SIL OFL 1.1**

[OTF](fonts/LightFaceGeometric1881-Regular.otf) · [TTF](fonts/LightFaceGeometric1881-Regular.ttf) · [WOFF2](web/LightFaceGeometric1881-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Light Face Geometric 1881"`. Designed for display sizes.

## Design

**Designer:** James A. St. John (named patentee)

**Foundry:** Central Type Foundry

**Observed:** The complete D12,123 alphabet includes the letters, figures, ligatures and original punctuation. Boston p. 156 explicitly lists the wide design as Light Face Geometric. Central and Boston, Ryan, and A.T.F. show the same design as Geometric.

**Reconstructed:** Straight strokes are fitted to registered plate geometry and the line weight measured from the 24-point Central and Boston impression. Digital spacing retains the wide proportions and the sloping cross-strokes of the original S and s.

## Sources

1. [James A. St. John, U.S. design patent D12,123 (1881), complete Geometric alphabet](https://patents.google.com/patent/USD12123S/en) — United States patent illustration published in 1881. Public domain in the United States. [Rights basis](https://patents.google.com/patent/USD12123S/en).
2. [Boston Type Foundry, Specimen Book (1889), printed p. 156](https://archive.org/details/specimenbookfrom00unse/page/n162/mode/1up) — 1889 United States publication in the public domain. Library of Congress copy, Internet Archive digitization. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
3. [Central and Boston Type Foundries, Popular Designs for Artistic Printers (1892), archive leaf 51](https://archive.org/details/CentralBoston1892Specimen/page/n51/mode/1up) — 1892 United States publication in the public domain. University of Michigan copy, Google Books and HathiTrust digitization. [Rights basis](https://archive.org/metadata/CentralBoston1892Specimen).
4. [John Ryan Foundry, Latest Standard Faces (1894), printed p. 220](https://archive.org/details/lateststandardfa00ryan/page/n226/mode/1up) — 1894 United States publication in the public domain. Internet Archive digitization. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
5. [American Type Founders, Pacific Coast Blue Book (1896), printed p. 365](https://archive.org/details/pacificcoastblue00amerrich/page/n369/mode/1up) — 1896 United States publication in the public domain. University of California Libraries copy, Internet Archive digitization. [Rights basis](https://archive.org/metadata/pacificcoastblue00amerrich).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build light-face-geometric-1881
python scripts/fontrevival.py check light-face-geometric-1881
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph light-face-geometric-1881 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
