# Bruce Antique 1897

Broad slab capitals with a low, sweeping Q. Lowercase input selects the narrower, lighter small capitals.

![Bruce Antique 1897 specimen](specimens/preview.png)

**1897 · Regular · Version 1.000 · 55 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/BruceAntique1897-Regular.otf) · [TTF](fonts/BruceAntique1897-Regular.ttf) · [WOFF2](web/BruceAntique1897-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Bruce Antique 1897"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the specimens

**Foundry:** George Bruce, New York

**Observed:** The Government Printing Office credits Bruce for the capitals and small capitals on page 69 of its 1897 Job Division book. Both alphabets run from A to Z. Page 128 of the 1904 Job Room book shows them in use and supplies the comma and period.

**Reconstructed:** I fitted the two alphabets independently, levelled the printed lines and regularised the stems, serifs and curves. The spacing, kerning and digital metrics are new.

## Sources

1. [United States Government Printing Office, Specimens of the Job Division Type, 1897, archive n145, printed page 69](https://archive.org/details/specimensofjobdi00unit/page/n145/mode/1up) — United States Government Printing Office publication of 1897. Public domain. [Rights basis](https://archive.org/details/specimensofjobdi00unit).
2. [United States Government Printing Office, Job Room Type Faces, 1904, archive n144, printed page 128](https://archive.org/details/123459_1904/page/n144/mode/1up) — United States Government Printing Office publication of 1904. Public domain. [Rights basis](https://archive.org/details/123459_1904).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build bruce-antique-1897
python scripts/fontrevival.py check bruce-antique-1897
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph bruce-antique-1897 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
