# Ryan Roman No. 11 1894

A high-contrast text Roman with narrow lowercase proportions and lining figures.

![Ryan Roman No. 11 1894 specimen](specimens/preview.png)

**1894 · Regular · Version 1.000 · 64 characters · MIT or SIL OFL 1.1**

[OTF](fonts/RyanRomanNo11-1894-Regular.otf) · [TTF](fonts/RyanRomanNo11-1894-Regular.ttf) · [WOFF2](web/RyanRomanNo11-1894-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Ryan Roman No. 11 1894"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the consulted specimen

**Foundry:** John Ryan Foundry, Baltimore

**Observed:** The Long Primer specimen supplies both complete alphabets, a separate small-cap alphabet and ten figures. The period comes from an adjacent passage.

**Reconstructed:** Digital metrics and spacing register the directly observed forms. Space has a digital advance.

## Sources

1. [John Ryan Foundry, Latest and Standard Faces in Type (1894), printed p. 34, Long Primer No. 11](https://archive.org/details/lateststandardfa00ryan/page/n40/mode/1up) — 1894 United States publication, public domain by age. Original Internet Archive JP2 member. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
2. [John Ryan Foundry, Latest and Standard Faces in Type (1894), printed p. 27, Nonpareil No. 11](https://archive.org/details/lateststandardfa00ryan/page/n33/mode/1up) — 1894 United States publication, public domain by age. Original Internet Archive JP2 member. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
3. [John Ryan Foundry, Latest and Standard Faces in Type (1894), printed p. 30, Minion No. 11](https://archive.org/details/lateststandardfa00ryan/page/n36/mode/1up) — 1894 United States publication, public domain by age. Original Internet Archive JP2 member. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build ryan-roman-no11-1894
python scripts/fontrevival.py check ryan-roman-no11-1894
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph ryan-roman-no11-1894 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
