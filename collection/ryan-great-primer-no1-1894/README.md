# Ryan Great Primer No. 1 1894

A high-contrast Roman with fine bracketed serifs, ball terminals, mixed case, small capitals and lining figures.

![Ryan Great Primer No. 1 1894 specimen](specimens/preview.png)

**1894 · Regular · Version 1.000 · 71 characters · MIT or SIL OFL 1.1**

[OTF](fonts/RyanGreatPrimerNo1-1894-Regular.otf) · [TTF](fonts/RyanGreatPrimerNo1-1894-Regular.ttf) · [WOFF2](web/RyanGreatPrimerNo1-1894-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Ryan Great Primer No. 1 1894"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the consulted specimen

**Foundry:** John Ryan Foundry, Baltimore

**Observed:** Printed p. 40 supplies uppercase, lowercase, small capitals, lining figures and comma. Pica No. 6 on printed p. 39 has the corresponding Roman letterforms and supplies æ, œ and the five ff, fi, ffi, fl and ffl ligatures.

**Reconstructed:** The digital spacing and metrics register the printed impressions. The space has a digital advance.

## Sources

1. [Latest and Standard Faces in Type, John Ryan Foundry, September 1894, printed p. 40, Great Primer No. 1, archive leaf 46](https://archive.org/details/lateststandardfa00ryan/page/n46/mode/1up) — 1894 United States publication, public domain by age. Original JP2 member retained from the Internet Archive copy. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
2. [Latest and Standard Faces in Type, John Ryan Foundry, September 1894, printed p. 39, Pica No. 6, archive leaf 45](https://archive.org/details/lateststandardfa00ryan/page/n45/mode/1up) — 1894 United States publication, public domain by age. Original JP2 member retained from the Internet Archive copy. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build ryan-great-primer-no1-1894
python scripts/fontrevival.py check ryan-great-primer-no1-1894
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph ryan-great-primer-no1-1894 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
