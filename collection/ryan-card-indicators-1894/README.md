# Ryan Card Indicators 1894

The four suit marks, four rank initials and decimal figures from the John Ryan Foundry’s Card Pips plate.

![Ryan Card Indicators 1894 specimen](specimens/preview.png)

**1894 · Regular · Version 1.000 · 19 characters · MIT or SIL OFL 1.1**

[OTF](fonts/RyanCardIndicators1894-Regular.otf) · [TTF](fonts/RyanCardIndicators1894-Regular.ttf) · [WOFF2](web/RyanCardIndicators1894-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Ryan Card Indicators 1894"`. Designed for display sizes.

## Design

**Designer:** Individual punchcutter unidentified

**Foundry:** John Ryan Foundry, Baltimore

**Observed:** Series Two and Series Three each print eight rank and suit characters and ten figures. Series Two supplies the principal drawings. Series Three gives alternate 2, 4, 7, Q, spade and club forms.

**Reconstructed:** The original orientations and proportions follow the printed examples. Digital spacing, keyboard mappings and the stylistic set provide access to the observed stock.

## Sources

1. [Latest and Standard Faces in Type, John Ryan Foundry (September 1894), printed p. 378, Card Pips Series Two and Three, archive leaf 284](https://archive.org/details/lateststandardfa00ryan/page/n284/mode/1up) — United States printing of 1894, public domain by age. Library of Congress copy held by Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build ryan-card-indicators-1894
python scripts/fontrevival.py check ryan-card-indicators-1894
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph ryan-card-indicators-1894 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
