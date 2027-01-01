# Farmer Gothic Extended 1897

Wide capitals with a low crossbar on A, a loop inside Q and a curved leg on R.

![Farmer Gothic Extended 1897 specimen](specimens/preview.png)

**1897 · Regular · Version 1.000 · 37 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/FarmerGothicExtended1897-Regular.otf) · [TTF](fonts/FarmerGothicExtended1897-Regular.ttf) · [WOFF2](web/FarmerGothicExtended1897-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Farmer Gothic Extended 1897"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the specimen

**Foundry:** A. D. Farmer & Son (attributed by the Government Printing Office)

**Observed:** The 1897 Job Division specimen labels Gothic Extended “Caps and figures” on page 45. The twelve-point case shows A through Y and all ten figures. The ten-point alphabet includes Z.

**Reconstructed:** I drew the capitals and figures from the two largest settings and levelled each line. The figures keep their different widths. I set the spacing and added pair kerning.

## Sources

1. [United States Government Printing Office, Specimens of the Job Division Type, 1897, archive n99, printed page 45](https://archive.org/details/specimensofjobdi00unit/page/n99/mode/1up) — United States Government Printing Office publication of 1897. Public domain. [Rights basis](https://archive.org/details/specimensofjobdi00unit).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build farmer-gothic-extended-1897
python scripts/fontrevival.py check farmer-gothic-extended-1897
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph farmer-gothic-extended-1897 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
