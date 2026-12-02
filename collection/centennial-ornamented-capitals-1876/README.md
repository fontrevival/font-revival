# Centennial Ornamented Capitals 1876

Sloping script capitals within individually engraved panels of hatchwork, curled leaves and scrolls.

![Centennial Ornamented Capitals 1876 specimen](specimens/preview.png)

**1876 · Regular · Version 1.000 · 27 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/CentennialOrnamentedCapitals1876-Regular.otf) · [TTF](fonts/CentennialOrnamentedCapitals1876-Regular.ttf) · [WOFF2](web/CentennialOrnamentedCapitals1876-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Centennial Ornamented Capitals 1876"`. Designed for display sizes.

## Design

**Designer:** Ornament engraver unidentified in the specimen

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** The complete ornamented A–Z is printed in the English Centennial Script form on p. 64 of both editions. The foundry’s illustrated announcement is dated 1876.

**Reconstructed:** Digital spacing, row alignment and photograph background normalization.

## Sources

1. [MacKellar, Smiths & Jordan, Eleventh Book, Centennial Script, printed p. 64 (Library of Congress, original 1878 edition)](https://archive.org/details/eleventhbookofsp00mack/page/n71/mode/1up) — Original United States printing specimen, public domain by age. Original native Internet Archive JP2 member. [Rights basis](https://archive.org/metadata/eleventhbookofsp00mack).
2. [MacKellar, Smiths & Jordan, Eleventh Book, Centennial Script, printed p. 64 (Cornell University Library, 1885 revised edition)](https://archive.org/details/cu31924032183760/page/n105/mode/1up) — Original United States printing specimen, public domain by age. Original native Internet Archive JP2 member. [Rights basis](https://archive.org/metadata/cu31924032183760).
3. [American Type Founders Collective Specimen, Centennial Script Series, printed p. 237](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-13-script-publicdomain.pdf#page=27) — Original United States type specimen, public domain by age. CircuitousRoot photograph of the Garland facsimile. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-13-script-publicdomain.pdf).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build centennial-ornamented-capitals-1876
python scripts/fontrevival.py check centennial-ornamented-capitals-1876
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph centennial-ornamented-capitals-1876 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
