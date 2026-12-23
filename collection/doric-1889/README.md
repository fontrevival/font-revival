# Doric 1889

Heavy display letters with bracketed slab serifs, rounded bowls and a substantial historical lowercase.

![Doric 1889 specimen](specimens/preview.png)

**1889 · Regular · Version 1.005 · 108 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Doric1889-Regular.otf) · [TTF](fonts/Doric1889-Regular.ttf) · [WOFF2](web/Doric1889-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Doric 1889"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the consulted historical specimen

**Foundry:** Boston and Central Type Foundries

**Observed:** Directly traced characters: 0123456789ABCDEFGHILMNOQRSTUVYacdehiklmnoqrstuv. Printed page 138, PDF page 144. Larger impressions anchor the master; smaller optical sizes supply additional characters. Crops are retained for separately labelled small-source reconstructions as well. Additional directly traced impressions supply JKbfgj. Exact editions, pages, crops, scale anchors and cleanup are recorded in source/tracing.json and reference/specimen-restoration-sources.json. The Pacific p. 410–411 showings supply original ¾, ⅞ and lowercase y. MacKellar, Smiths & Jordan’s 1885 Doric specimen supplies native impressions of P, W, p and w. The Doric settings on page 251 of the Chicago guide for 1890 supply ¼ and ½.

**Reconstructed:** Inferred companion letters and figures: XZxz. Separate two ink contacts in ½. Punctuation and remaining symbols are new project drawings. Both historical cases are retained. Spacing and harmonisation of optical sizes are modern choices. The 1889 suffix dates the source, not a claim of first release.

## Sources

1. [Specimen book from the Boston type foundry (1889), Doric; printed p. 138, one-based PDF page 144, Internet Archive leaf 144](https://archive.org/details/specimenbookfrom00unse/page/n144/mode/1up) — 1889 US publication, public domain under the maximum historical 95-year term. Library of Congress scan hosted by Internet Archive; retained institutional metadata says the Library is unaware of copyright restrictions. Original native JP2 leaf; no modern digital typeface used. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
2. [GPO Job Division 1897, printed p. 75, leaf 157](https://archive.org/details/specimensofjobdi00unit/page/n157/mode/1up) — 1897 US publication, public domain by age. Historical scan and institutional metadata retained; no modern digital font used. Native JP2 page. [Rights basis](https://archive.org/metadata/specimensofjobdi00unit).
3. [ATF 1898, leaf 226](https://archive.org/details/deskbookofprinti00amer/page/n226/mode/1up) — 1898 US publication, public domain by age. Historical scan and institutional metadata retained; no modern digital font used. Native JP2 page. [Rights basis](https://archive.org/metadata/deskbookofprinti00amer).
4. [ATF 1898, leaf 227](https://archive.org/details/deskbookofprinti00amer/page/n227/mode/1up) — 1898 US publication, public domain by age. Historical scan and institutional metadata retained; no modern digital font used. Native JP2 page. [Rights basis](https://archive.org/metadata/deskbookofprinti00amer).
5. [ATF Pacific Coast Blue Book (1896), Doric, p. 410, archive leaf 414](https://archive.org/details/pacificcoastblue00amerrich/page/n414/mode/1up) — Original United States publication in the public domain by age. University of California Libraries copy, digitized by Internet Archive. [Rights basis](https://archive.org/metadata/pacificcoastblue00amerrich).
6. [ATF Pacific Coast Blue Book (1896), Doric, p. 411, archive leaf 415](https://archive.org/details/pacificcoastblue00amerrich/page/n415/mode/1up) — Original United States publication in the public domain by age. University of California Libraries copy, digitized by Internet Archive. [Rights basis](https://archive.org/metadata/pacificcoastblue00amerrich).
7. [MacKellar, Smiths & Jordan, Eleventh Book of Specimens, revised 1885, Dorics, printed p. 214](https://archive.org/details/cu31924032183760/page/n301/mode/1up) — Original 1885 United States foundry specimen, public domain by age. Cornell University Library native Internet Archive scan. [Rights basis](https://archive.org/metadata/cu31924032183760).
8. [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 259, printed page 251.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=259) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build doric-1889
python scripts/fontrevival.py check doric-1889
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph doric-1889 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
