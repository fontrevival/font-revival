# Roundhead 1883

William W. Jackson’s condensed display face with rounded crowns, descending capitals and ranging figures.

![Roundhead 1883 specimen](specimens/preview.png)

**1883 · Regular · Version 1.000 · 66 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Roundhead1883-Regular.otf) · [TTF](fonts/Roundhead1883-Regular.ttf) · [WOFF2](web/Roundhead1883-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Roundhead 1883"`. Designed for display sizes.

## Design

**Designer:** William W. Jackson

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** The 1885 commercial plate supplies the type as sold and the best large impressions. The 1883 signed design patent preserves the complete Latin alphabets. Ranging figures, comma, hyphen and the decorative word and are original MacKellar sorts.

**Reconstructed:** Digital scales, baseline alignment and advance spacing. The original separately cast illustrated word and is accessible on the ampersand key.

## Sources

1. [MacKellar, Smiths & Jordan, Eleventh Book of Specimens, 1885, p. 312, Cornell copy](https://archive.org/details/cu31924032183760/page/n387/mode/1up) — Original United States material published in 1883 or 1885, public domain by age. [Rights basis](https://archive.org/metadata/cu31924032183760).
2. [William W. Jackson, US Design Patent 14,255, sheet 1, September 4, 1883](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014255) — Original United States material published in 1883 or 1885, public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014255).
3. [US Design Patent 14,255, signed grant and letter-press description, complete PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014255) — Original United States material published in 1883 or 1885, public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D014255).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build roundhead-1883
python scripts/fontrevival.py check roundhead-1883
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph roundhead-1883 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
