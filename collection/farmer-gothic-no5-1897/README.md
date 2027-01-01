# Farmer Gothic No. 5 1897

Light capitals and small capitals with a loop inside Q, a curved leg on R and a spur on G.

![Farmer Gothic No. 5 1897 specimen](specimens/preview.png)

**1897 · Regular · Version 1.000 · 65 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/FarmerGothicNo51897-Regular.otf) · [TTF](fonts/FarmerGothicNo51897-Regular.ttf) · [WOFF2](web/FarmerGothicNo51897-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Farmer Gothic No. 5 1897"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the specimens

**Foundry:** A. D. Farmer & Son

**Observed:** The Government Printing Office printed the alphabets and proportional figures in its 1897 Job Division specimen, cabinet 7. The 1904 document room book credits Farmer in cases 139 to 141 and shows the two heights together.

**Reconstructed:** I fitted separate capital and small-capital outlines to the printed rows, levelled the baselines and opened the counters. The hyphen and period follow the 1904 settings. Spacing and kerning are new.

## Sources

1. [United States Government Printing Office, Specimens of the Job Division Type, 1897, archive n95, printed page 43](https://archive.org/details/specimensofjobdi00unit/page/n95/mode/1up) — United States Government Printing Office publication of 1897. Public domain. [Rights basis](https://archive.org/details/specimensofjobdi00unit).
2. [United States Government Printing Office, Specimen Book of Type, 1904, archive n41, printed page 18](https://archive.org/details/specimenbookofty00unit_0/page/n41/mode/1up) — United States Government Printing Office publication of 1904. Public domain. [Rights basis](https://archive.org/details/specimenbookofty00unit_0).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build farmer-gothic-no5-1897
python scripts/fontrevival.py check farmer-gothic-no5-1897
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph farmer-gothic-no5-1897 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
