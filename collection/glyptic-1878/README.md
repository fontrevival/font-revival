# Glyptic 1878

Herman Ihlenburg’s high-contrast ornamental capitals with characteristic curled counters and split terminals.

![Glyptic 1878 specimen](specimens/preview.png)

**1878 · Regular · Version 1.001 · 39 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/Glyptic1878-Regular.otf) · [TTF](fonts/Glyptic1878-Regular.ttf) · [WOFF2](web/Glyptic1878-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Glyptic 1878"`. Designed for display sizes.

## Design

**Designer:** Herman Ihlenburg

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** Signed US Design Patent 10,517 prints the complete capitals and figures with the ornamental ampersand. Early commercial impressions restore the hairlines of 7 and 8. Three original MacKellar editions document the commercial type, including the same original called simply Glyptic. The 1878 named Great Primer showing supplies the original comma. Two Glyptic lines in the same book’s preface independently corroborate the letterforms and comma.

**Reconstructed:** Digital sidebearings and slight baseline normalization of the original patent printing.

## Sources

1. [Herman Ihlenburg, US Design Patent 10,517, March 12, 1878, signed grant](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D010517) — Original United States specimen or signed grant published in 1878–1892, public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D010517).
2. [Native sheet from US Design Patent 10,517](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D010517) — Original United States specimen or signed grant published in 1878–1892, public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D010517).
3. [Eleventh Book of Specimens (1878), Glyptic and Monastic Shaded, p. 374](https://archive.org/details/eleventhbookofsp00mack/page/n377/mode/1up) — Original United States specimen or signed grant published in 1878–1892, public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack/page/n377/mode/1up).
4. [Eleventh Book of Specimens (1885), Glyptic, p. 374](https://archive.org/details/cu31924032183760/page/n453/mode/1up) — Original United States specimen or signed grant published in 1878–1892, public domain by age. [Rights basis](https://archive.org/details/cu31924032183760/page/n453/mode/1up).
5. [Specimens of Printing Types (1892), Glyptic, p. 262](https://archive.org/details/specimensofprint00mackrich/page/n230/mode/1up) — Original United States specimen or signed grant published in 1878–1892, public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich/page/n230/mode/1up).
6. [Eleventh Book of Specimens (1878), foundry preface and signature, archive leaf 13](https://archive.org/details/eleventhbookofsp00mack/page/n13/mode/1up) — Original 1878 US foundry publication in the public domain by age. Unchanged University of California Libraries native scan. [Rights basis](https://archive.org/details/eleventhbookofsp00mack/page/n13/mode/1up).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build glyptic-1878
python scripts/fontrevival.py check glyptic-1878
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph glyptic-1878 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
