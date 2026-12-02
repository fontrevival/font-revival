# Epitaph 1889

Angular display capitals with rising crossbars, bowed M stems and sharply cut terminals.

![Epitaph 1889 specimen](specimens/preview.png)

**1889 · Regular · Version 1.004 · 104 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/Epitaph1889-Regular.otf) · [TTF](fonts/Epitaph1889-Regular.ttf) · [WOFF2](web/Epitaph1889-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Epitaph 1889"`. Designed for display sizes.

## Design

**Designer:** John K. Rogers

**Foundry:** Boston and Central Type Foundries. Earlier casting shown by Cincinnati Type Foundry.

**Observed:** Directly sampled characters: 2345789ABCDEFGHIKLMNOPRSTUVWYZ. The source is printed page 172, PDF page 178. Larger sizes anchor the master and smaller impressions supply missing sorts. Additional directly traced impressions supply 016JX. Exact editions, pages, crops, scale anchors and cleanup are recorded in source/tracing.json and reference/specimen-restoration-sources.json. The original Cincinnati Type Foundry 1882 plate supplies the square period after MECHANIC. The 1881 design patent supplies Q, comma, hyphen, apostrophe, exclamation point, question mark, dollar and ampersand.

**Reconstructed:** The original specimens directly supply all letters and figures. Additional keyboard punctuation uses documented project drawings. Lowercase input aliases capitals. Spacing and harmonisation of original sizes are modern choices. The 1889 suffix dates the Boston specimen.

## Sources

1. [Specimen book from the Boston type foundry (1889), Epitaph; printed p. 172, one-based PDF page 178, Internet Archive leaf 178](https://archive.org/details/specimenbookfrom00unse/page/n178/mode/1up) — 1889 US publication, public domain under the maximum historical 95-year term. Library of Congress scan hosted by Internet Archive; retained institutional metadata says the Library is unaware of copyright restrictions. Original native JP2 leaf; no modern digital typeface used. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
2. [ATF 1898, leaf 424](https://archive.org/details/deskbookofprinti00amer/page/n424/mode/1up) — 1898 US publication, public domain by age. Historical scan and institutional metadata retained; no modern digital font used. Native JP2 page. [Rights basis](https://archive.org/metadata/deskbookofprinti00amer).
3. [ATF 1897, leaf 226](https://archive.org/details/cu31924014559730/page/n226/mode/1up) — 1897 US publication, public domain by age. Historical scan and institutional metadata retained; no modern digital font used. Native JP2 page. [Rights basis](https://archive.org/metadata/cu31924014559730).
4. [Cincinnati Type Foundry, Fifteenth Book of Specimens (1882), Epitaph, p. 47](https://archive.org/details/fifteenthbookofs00cincrich/page/n77/mode/1up) — Original foundry specimen published in 1882, public domain by age. Unchanged Bancroft Library scan. [Rights basis](https://archive.org/metadata/fifteenthbookofs00cincrich).
5. [John K. Rogers, U.S. Design Patent No. 12,120, January 11, 1881, drawing sheet](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D012120) — Public-domain 1881 U.S. design patent. Bilevel drawing image extracted from the USPTO PDF without resizing. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D012120).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build epitaph-1889
python scripts/fontrevival.py check epitaph-1889
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph epitaph-1889 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
