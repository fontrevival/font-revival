# Columbus Initials 1894

Twelve ornamental initials with swash terminals. The OpenType Outline Initials set switches to the separately printed hollow cut.

![Columbus Initials 1894 specimen](specimens/preview.png)

**1894 · Regular · Version 1.000 · 13 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/ColumbusInitials1894-Regular.otf) · [TTF](fonts/ColumbusInitials1894-Regular.ttf) · [WOFF2](web/ColumbusInitials1894-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Columbus Initials 1894"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the consulted specimen

**Foundry:** John Ryan Foundry, Baltimore, specimen seller

**Observed:** The separate Columbus Initials and Columbus Outline Initials columns each print the complete sold set of twelve characters. Every filled and outline form comes from its own native impression.

**Reconstructed:** Proportional spacing, paired advance widths and baseline placement are digital interpretations of the original separate initial settings.

## Sources

1. [Latest and Standard Faces in Type, John Ryan Foundry (September 1894), Columbus Initials, printed p. 70, archive leaf 76](https://archive.org/details/lateststandardfa00ryan/page/n76/mode/1up) — 1894 United States publication, public domain by age. Original archived JP2 retained. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
2. [Latest and Standard Faces in Type, John Ryan Foundry (September 1894), Columbus Outline Initials, printed p. 71, archive leaf 77](https://archive.org/details/lateststandardfa00ryan/page/n77/mode/1up) — 1894 United States publication, public domain by age. Original archived JP2 retained. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build columbus-initials-1894
python scripts/fontrevival.py check columbus-initials-1894
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph columbus-initials-1894 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
