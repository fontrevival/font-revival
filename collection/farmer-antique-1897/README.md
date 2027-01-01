# Farmer Antique 1897

A light, wide slab serif with a looped Q, a long curl on R and short descenders. Includes the fi and fl ligatures.

![Farmer Antique 1897 specimen](specimens/preview.png)

**1897 · Regular · Version 1.000 · 69 characters · MIT or SIL OFL 1.1**

[OTF](fonts/FarmerAntique1897-Regular.otf) · [TTF](fonts/FarmerAntique1897-Regular.ttf) · [WOFF2](web/FarmerAntique1897-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Farmer Antique 1897"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the specimens

**Foundry:** A. D. Farmer & Son (attributed from the mark A D F)

**Observed:** The 1897 Job Division book of the United States Government Printing Office shows the alphabets on page 34. The seven cases carry the mark A D F. In 1904 the Job Room book shows the same cases together on page 48. The two zeros in 50 and 10 complete the figures. The fi of first and fl of flesh show the two joined forms.

**Reconstructed:** One display alphabet follows the larger settings, with Q, the last letters of the alphabet and several figures drawn from smaller sizes. I corrected line slope, unified the weights and fitted the letters to a common baseline. Spacing, kerning and the equal advances of the figures are editorial.

## Sources

1. [United States Government Printing Office, Specimens of the Job Division Type, 1897, archive n77, printed page 34](https://archive.org/details/specimensofjobdi00unit/page/n77/mode/1up) — United States Government Printing Office publication of 1897. Public domain. [Rights basis](https://archive.org/details/specimensofjobdi00unit).
2. [United States Government Printing Office, Job Room Type Faces, 1904, archive n64, printed page 48](https://archive.org/details/123459_1904/page/n64/mode/1up) — United States Government Printing Office publication of 1904. Public domain. [Rights basis](https://archive.org/details/123459_1904).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build farmer-antique-1897
python scripts/fontrevival.py check farmer-antique-1897
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph farmer-antique-1897 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
