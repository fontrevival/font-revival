# Eastlake 1879

Narrow decorated capitals with hairline strokes, angular terminals and diamond details.

![Eastlake 1879 specimen](specimens/preview.png)

**1879 · Regular · Version 1.000 · 37 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/Eastlake1879-Regular.otf) · [TTF](fonts/Eastlake1879-Regular.ttf) · [WOFF2](web/Eastlake1879-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Eastlake 1879"`. Designed for display sizes.

## Design

**Designer:** Attributed to William W. Jackson

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia. Also shown by John Ryan Foundry and American Type Founders.

**Observed:** All twenty-six capitals and ten figures. The Collective Specimen supplies Z, the Pacific Coast Blue Book supplies J and K, and the Ryan specimen supplies Q.

**Reconstructed:** Digital spacing and baseline alignment. The outlines follow the original printed impressions.

## Sources

1. [American Type Founders Collective Specimen (1896), Eastlake Series, p. 298](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-smallpart-196-eastlake-series-msj-publicdomain.pdf) — Nineteenth-century United States publication, public domain by age. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-smallpart-196-eastlake-series-msj-publicdomain.pdf).
2. [American Type Founders Pacific Coast Blue Book (1896), Eastlake, p. 364, archive leaf 368](https://archive.org/details/pacificcoastblue00amerrich/page/n368/mode/1up) — Nineteenth-century United States publication, public domain by age. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich/page/n368/mode/1up).
3. [John Ryan Foundry, Latest and Standard Faces in Type (1894), Eastlake, p. 99, archive leaf 105](https://archive.org/details/lateststandardfa00ryan/page/n105/mode/1up) — Nineteenth-century United States publication, public domain by age. [Rights basis](https://archive.org/details/lateststandardfa00ryan/page/n105/mode/1up).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build eastlake-1879
python scripts/fontrevival.py check eastlake-1879
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph eastlake-1879 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
