# Spiral Art Initials 1889

A complete decorative capital alphabet with fine spiral swashes and pendants.

![Spiral Art Initials 1889 specimen](specimens/preview.png)

**1889 · Regular · Version 1.000 · 27 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/SpiralArtInitials1889-Regular.otf) · [TTF](fonts/SpiralArtInitials1889-Regular.ttf) · [WOFF2](web/SpiralArtInitials1889-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Spiral Art Initials 1889"`. Designed for display sizes.

## Design

**Designer:** Individual artist uncredited

**Foundry:** Boston Type Foundry

**Observed:** Boston p. 237 identifies the 72-point and 48-point Art Initials as original design. Ryan p. 382 shows the same complete alphabet and seven flourishes in both printed sizes.

**Reconstructed:** The larger original character impressions share a measured baseline and proportional spacing. Descending swashes preserve their relationships to smaller cap-height-only letters.

## Sources

1. [Specimen book from the Boston type foundry (1889), printed p. 237; PDF page 243, Internet Archive leaf 243](https://archive.org/details/specimenbookfrom00unse/page/237/mode/1up) — 1889 US publication; public domain in the United States under the maximum 95-year term. Library of Congress scan hosted by Internet Archive; its recorded assessment says the Library is unaware of copyright restrictions. Metadata and page map are retained locally. No modern redraw was used. [Rights basis](https://www.copyright.gov/circs/circ15a.pdf).
2. [John Ryan Foundry, Latest and Standard Faces in Type (1894), Art Initials, printed p. 382, archive leaf 288](https://archive.org/details/lateststandardfa00ryan/page/n288/mode/1up) — 1894 United States publication in the public domain by age. Library of Congress copy digitized by Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build spiral-art-initials-1889
python scripts/fontrevival.py check spiral-art-initials-1889
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph spiral-art-initials-1889 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
