# Title Black 1881

William W. Jackson’s wide, sharp blackletter with original high-contrast ornamental capitals.

![Title Black 1881 specimen](specimens/preview.png)

**1881 · Regular · Version 1.000 · 64 characters · MIT or SIL OFL 1.1**

[OTF](fonts/TitleBlack1881-Regular.otf) · [TTF](fonts/TitleBlack1881-Regular.ttf) · [WOFF2](web/TitleBlack1881-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Title Black 1881"`. Designed for display sizes.

## Design

**Designer:** William W. Jackson

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** US Design Patent 12,561 gives both full alphabets. The 1885 MacKellar specimen names the face Title Black and supplies the complete figures, hyphen and clearer commercial impressions of selected capitals.

**Reconstructed:** Digital spacing and consistent baseline registration between original impressions.

## Sources

1. [MacKellar, Smiths & Jordan, Eleventh Book of Specimens (1885), Title Black, p. 519](https://archive.org/details/cu31924032183760/page/n593/mode/1up) — Original United States letterpress specimen or signed patent, public domain by age. [Rights basis](https://archive.org/details/cu31924032183760/page/n593/mode/1up).
2. [William W. Jackson, US Design Patent 12,561, original drawing](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D012561) — Original United States letterpress specimen or signed patent, public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D012561).
3. [William W. Jackson, US Design Patent 12,561, November 1, 1881](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D012561) — Original United States letterpress specimen or signed patent, public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D012561).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build title-black-1881
python scripts/fontrevival.py check title-black-1881
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph title-black-1881 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
