# American Type Founders Company Hebrew No. 1 1896

Square Hebrew book type with a complete base alphabet, descending finals and historical justification sorts.

![American Type Founders Company Hebrew No. 1 1896 specimen](specimens/preview.png)

**1896 · Regular · Version 1.000 · 36 characters · MIT or SIL OFL 1.1**

[OTF](fonts/AmericanTypeFoundersCompanyHebrewNo11896-Regular.otf) · [TTF](fonts/AmericanTypeFoundersCompanyHebrewNo11896-Regular.ttf) · [WOFF2](web/AmericanTypeFoundersCompanyHebrewNo11896-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "American Type Founders Company Hebrew No. 1 1896"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the specimen

**Foundry:** American Type Founders Company

**Observed:** Complete plain Hebrew alphabet and final letters, five wide justification letters and the Alef-Lamed ligature from the 10-point stock rows. Maqaf and sof pasuq follow the original 12-point prose.

**Reconstructed:** Digital sidebearings, word space and OpenType substitutions.

## Sources

1. [American Type Founders Collective Specimen (1896), Hebrew No. 1, printed p. 25](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-03-furniture-rule-music-greek-hebrew-publicdomain.pdf) — Original 1896 United States publication, public domain by age. Exact embedded JPEG from the Garland copy. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-03-furniture-rule-music-greek-hebrew-publicdomain.pdf).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build american-type-founders-company-hebrew-no1-1896
python scripts/fontrevival.py check american-type-founders-company-hebrew-no1-1896
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph american-type-founders-company-hebrew-no1-1896 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
