# Facade Condensed 1892

Extremely narrow display letters with rising crossbars, fine serifs and tall lowercase.

![Facade Condensed 1892 specimen](specimens/preview.png)

**1892 · Regular · Version 1.000 · 69 characters · MIT or SIL OFL 1.1**

[OTF](fonts/FacadeCondensed1892-Regular.otf) · [TTF](fonts/FacadeCondensed1892-Regular.ttf) · [WOFF2](web/FacadeCondensed1892-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Facade Condensed 1892"`. Designed for display sizes.

## Design

**Designer:** Unrecorded

**Foundry:** Boston Type Foundry

**Observed:** Boston’s caps and mixed-case offerings share the same capitals, as the 1898 ATF Desk Book explains. The original specimen supplies the principal designs. Cleveland’s printed p. 174 shows capital J in Justly. ATF’s New York specimens supply Q, X, Z and lowercase x. The GPO job room copy supplies lowercase j and z.

**Reconstructed:** Spacing, common alignment across the historic bodies, and the space sort are editorial. Every visible encoded character has a directly observed metal-type source.

## Sources

1. [Central and Boston Type Foundries, Popular Designs for Artistic Printers (1892), Facade Condensed, archive leaf 68](https://archive.org/details/CentralBoston1892Specimen/page/n68/mode/1up) — Public domain in the United States. University of Michigan copy, Google Books and HathiTrust digitization. [Rights basis](https://archive.org/metadata/CentralBoston1892Specimen).
2. [Central and Boston Type Foundries, Popular Designs for Artistic Printers (1892), Facade Condensed No. 2, archive leaf 66](https://archive.org/details/CentralBoston1892Specimen/page/n66/mode/1up) — Public domain in the United States. University of Michigan copy, Google Books and HathiTrust digitization. [Rights basis](https://archive.org/metadata/CentralBoston1892Specimen).
3. [Central and Boston Type Foundries, Popular Designs for Artistic Printers (1892), Facade Condensed No. 2, archive leaf 67](https://archive.org/details/CentralBoston1892Specimen/page/n67/mode/1up) — Public domain in the United States. University of Michigan copy, Google Books and HathiTrust digitization. [Rights basis](https://archive.org/metadata/CentralBoston1892Specimen).
4. [Cleveland Type Foundry, Catalogue and Price List (1893), Facade Condensed No. 2, printed p. 174](https://www.galleyrack.com/images/artifice/letters/press/noncomptype/typography/atf/cleveland-type-foundry-1893-google---Catalogue_and_Price_List_of_Type_and_Mat.pdf) — Public domain in the United States. Digitized by Google Books. The archived one-page PDF is access page 180. [Rights basis](https://www.galleyrack.com/images/artifice/letters/press/noncomptype/typography/atf/cleveland-type-foundry-1893-google---Catalogue_and_Price_List_of_Type_and_Mat.pdf).
5. [American Type Founders, Pacific Coast Blue Book (1896), Facade Condensed, printed p. 385](https://archive.org/details/pacificcoastblue00amerrich/page/n389/mode/1up) — Public domain in the United States. University of California Libraries copy, Internet Archive digitization. [Rights basis](https://archive.org/metadata/pacificcoastblue00amerrich).
6. [American Type Founders, Specimens of Printing Types (1897), Facade Condensed, printed p. 260](https://archive.org/details/specimensofprint00amerrich/page/n312/mode/1up) — Public domain in the United States. University of California Libraries copy, Internet Archive digitization. [Rights basis](https://archive.org/metadata/specimensofprint00amerrich).
7. [American Type Founders, Specimens of Printing Types (1897), Facade Condensed No. 2, printed p. 261](https://archive.org/details/specimensofprint00amerrich/page/n313/mode/1up) — Public domain in the United States. University of California Libraries copy, Internet Archive digitization. [Rights basis](https://archive.org/metadata/specimensofprint00amerrich).
8. [American Type Founders, Desk Book of Printing Types (1898), Facade Condensed No. 2, printed p. 342](https://archive.org/details/deskbookofprinti00amer/page/n350/mode/1up) — Public domain in the United States. Internet Archive digitization. The foundry says that both names use the same capitals. [Rights basis](https://archive.org/metadata/deskbookofprinti00amer).
9. [American Type Founders, Desk Book of Printing Types (1898), Facade Condensed, printed p. 340](https://archive.org/details/deskbookofprinti00amer/page/n348/mode/1up) — Public domain in the United States. Internet Archive digitization. Includes larger figure impressions. [Rights basis](https://archive.org/metadata/deskbookofprinti00amer).
10. [American Type Founders, Desk Book of Printing Types (1898), Facade Condensed, printed p. 341](https://archive.org/details/deskbookofprinti00amer/page/n349/mode/1up) — Public domain in the United States. Internet Archive digitization. Includes the dollar sign in a named setting. [Rights basis](https://archive.org/metadata/deskbookofprinti00amer).
11. [United States Government Printing Office, Job Room Type Faces (1904), Facade, printed p. 51](https://archive.org/details/123459_1904/page/n67/mode/1up) — Public domain in the United States. Public domain United States government publication. The diagnostic sharp crossbars and narrow tall lowercase match Facade Condensed No. 2. [Rights basis](https://archive.org/metadata/123459_1904).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build facade-condensed-1892
python scripts/fontrevival.py check facade-condensed-1892
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph facade-condensed-1892 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
