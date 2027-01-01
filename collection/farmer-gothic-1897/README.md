# Farmer Gothic 1897

Broad Gothic capitals with a curved leg on R, a shallow tail on Q and a compact, closely joined lowercase.

![Farmer Gothic 1897 specimen](specimens/preview.png)

**1897 · Regular · Version 1.000 · 63 characters · MIT or SIL OFL 1.1**

[OTF](fonts/FarmerGothic1897-Regular.otf) · [TTF](fonts/FarmerGothic1897-Regular.ttf) · [WOFF2](web/FarmerGothic1897-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Farmer Gothic 1897"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the specimens

**Foundry:** A. D. Farmer & Son (attributed by the Government Printing Office)

**Observed:** Page 44 of the Government Printing Office Job Division book shows nine Gothic alphabets marked A D F. The first two include both cases and all ten figures. The larger settings show the fine joins in a, b and d.

**Reconstructed:** I used the largest example of each letter, from the 12-point W to the 48-point A. I used the clearer figures of John Ryan’s matching 18-point Gothic No. 4, with the larger 36-point setting for 1. I aligned and spaced the characters for use together.

## Sources

1. [United States Government Printing Office, Specimens of the Job Division Type, 1897, archive n97, printed page 44](https://archive.org/details/specimensofjobdi00unit/page/n97/mode/1up) — United States Government Printing Office publication of 1897. Public domain. [Rights basis](https://archive.org/details/specimensofjobdi00unit).
2. [John Ryan Foundry, Baltimore, 1894, archive n165, printed page 159](https://archive.org/details/lateststandardfa00ryan/page/n165/mode/1up) — United States publication of 1894. Public domain by age. [Rights basis](https://archive.org/details/lateststandardfa00ryan).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build farmer-gothic-1897
python scripts/fontrevival.py check farmer-gothic-1897
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph farmer-gothic-1897 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
