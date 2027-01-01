# Celtic No. 2 1897

Light serif capitals and flowing figures from the twelve-point Celtic No. 2 cut, with gently bowed crossbars and a sweeping Q tail.

![Celtic No. 2 1897 specimen](specimens/preview.png)

**1897 · Regular · Version 1.002 · 39 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/CelticNo21897-Regular.otf) · [TTF](fonts/CelticNo21897-Regular.ttf) · [WOFF2](web/CelticNo21897-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Celtic No. 2 1897"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the consulted historical specimens

**Foundry:** Farmer, as credited in the Government Printing Office document specimen

**Observed:** MacKellar’s Handy Book of 1876 shows Pica Celtic No. 2 on page 149. The 1892 Compact Book repeats DESIGNERS on page 235. The 1897 Government Printing Office specimen supplies Q and U–Z. The census specimen gives A–P and all ten figures. The 1904 document specimen names Farmer and supplies R, S, T and the period. The card on page 39 of Job Room Type Faces supplies the ampersand.

**Reconstructed:** The revised R and S follow the twelve-point line in the Compact Book. The curves preserve the proportions and spacing of the base master. Scale, alignment and spacing are editorial.

## Sources

1. [Specimens of the job division type, Government Printing Office (1897), Celtic No. 2; printed p. 25, archive leaf 59](https://archive.org/details/specimensofjobdi00unit/page/n59/mode/1up) — 1897 United States publication, public domain by age. Library of Congress scan hosted by Internet Archive; institutional metadata and exact historical JP2 retained. No modern digital typeface was traced. [Rights basis](https://archive.org/metadata/specimensofjobdi00unit).
2. [Specimens of type faces, brass, rule, etc (1900), Celtic No. 2; printed p. 1, archive leaf 3](https://archive.org/details/specimensoftypef00unit_0/page/n3/mode/1up) — 1900 United States publication, public domain by age. Library of Congress scan hosted by Internet Archive; institutional metadata and exact historical JP2 retained. No modern digital typeface was traced. [Rights basis](https://archive.org/metadata/specimensoftypef00unit_0).
3. [Specimen book of type (1904), Celtic No. 2; printed p. 39, archive leaf 83](https://archive.org/details/specimenbookofty00unit_0/page/n83/mode/1up) — 1904 United States publication, public domain by age. Library of Congress scan hosted by Internet Archive; institutional metadata and exact historical JP2 retained. No modern digital typeface was traced. [Rights basis](https://archive.org/metadata/specimenbookofty00unit_0).
4. [Job room type faces (1904), Celtic No. 2; printed p.39, archive leaf55; assembled card ampersand](https://archive.org/details/123459_1904/page/n55/mode/1up) — 1904 United States publication, public domain by age. Historical native scan retained for comparison; no modern digital typeface used. [Rights basis](https://archive.org/metadata/123459_1904).
5. [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n217, printed page 149](https://archive.org/details/printershandyboo00mack/page/n217/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
6. [Compact Book of Specimens, twentieth issue, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n205, printed page 235](https://archive.org/details/specimensofprint00mackrich/page/n205/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build celtic-no2-1897
python scripts/fontrevival.py check celtic-no2-1897
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph celtic-no2-1897 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
