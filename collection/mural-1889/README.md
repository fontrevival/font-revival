# Mural 1889

Light display capitals with broad proportions, rising crossbars and flared serif terminals.

![Mural 1889 specimen](specimens/preview.png)

**1889 · Regular · Version 1.003 · 104 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/Mural1889-Regular.otf) · [TTF](fonts/Mural1889-Regular.ttf) · [WOFF2](web/Mural1889-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Mural 1889"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the consulted historical specimen

**Foundry:** Boston and Central Type Foundries

**Observed:** Directly sampled characters: 35689ABCDEFGHIKLMNOPQRSTUVW. Printed page 190, PDF page 196. Larger impressions anchor the master; smaller sizes supply additional characters. Original impressions of X, Y and 0 come from the 1896 ATF Collective specimen, printed p. 372. Additional directly traced impressions supply 1247J. Exact editions, pages, crops, scale anchors and cleanup are recorded in source/tracing.json and reference/specimen-restoration-sources.json.

**Reconstructed:** Z is an inferred companion letter. Punctuation and remaining symbols are new project drawings. Lowercase input aliases the capitals. Spacing and harmonisation of optical sizes are modern choices. The 1889 suffix dates the source, not a claim of first release.

## Sources

1. [Specimen book from the Boston type foundry (1889), Mural; printed p. 190, one-based PDF page 196, Internet Archive leaf 196](https://archive.org/details/specimenbookfrom00unse/page/n196/mode/1up) — 1889 US publication, public domain under the maximum historical 95-year term. Library of Congress scan hosted by Internet Archive; retained institutional metadata says the Library is unaware of copyright restrictions. Original native JP2 leaf; no modern digital typeface used. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
2. [ATF 1898, leaf 344](https://archive.org/details/deskbookofprinti00amer/page/n344/mode/1up) — 1898 US publication, public domain by age. Historical scan and institutional metadata retained; no modern digital font used. Native JP2 page. [Rights basis](https://archive.org/metadata/deskbookofprinti00amer).
3. [ATF 1898, leaf 345](https://archive.org/details/deskbookofprinti00amer/page/n345/mode/1up) — 1898 US publication, public domain by age. Historical scan and institutional metadata retained; no modern digital font used. Native JP2 page. [Rights basis](https://archive.org/metadata/deskbookofprinti00amer).
4. [American Type Founders Collective Specimen (1896), Mural Series, printed p. 372](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-smallpart-254-the-mural-series-boston-type-foundry-publicdomain.pdf) — United States publication from 1896, public domain by age. Native embedded JPEG from the digitized Garland reproduction. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build mural-1889
python scripts/fontrevival.py check mural-1889
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph mural-1889 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
