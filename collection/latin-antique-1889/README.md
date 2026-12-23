# Latin Antique 1889

Broad display letters with tapered serifs, open round bowls and a lightly contrasted historical lowercase.

![Latin Antique 1889 specimen](specimens/preview.png)

**1889 · Regular · Version 1.004 · 105 characters · MIT or SIL OFL 1.1**

[OTF](fonts/LatinAntique1889-Regular.otf) · [TTF](fonts/LatinAntique1889-Regular.ttf) · [WOFF2](web/LatinAntique1889-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Latin Antique 1889"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the consulted historical specimen

**Foundry:** Boston and Central Type Foundries

**Observed:** Directly traced characters: 012345679ABCDEFGHIJKLMNOPQRSTUXacdefgiklmnorstuvwy. Printed page 139, PDF page 145. Larger impressions anchor the master; smaller optical sizes supply additional characters. Crops are retained for separately labelled small-source reconstructions as well. Additional directly traced impressions supply 8VWYZbhjpqxz. Exact editions, pages, crops, scale anchors and cleanup are recorded in source/tracing.json and reference/specimen-restoration-sources.json. Pacific p. 405 directly supplies the dollar sign, comma and pound sterling sign. Marder, Luse & Co. supply a printed hyphen on page 286 and clearer e, g, r and 3 on page 287 of their 1890 guide.

**Reconstructed:** The remaining punctuation and symbols are new project drawings. Both historical cases are retained. Spacing and harmonisation of optical sizes are modern choices. The 1889 suffix dates the source.

## Sources

1. [Specimen book from the Boston type foundry (1889), Latin Antique; printed p. 139, one-based PDF page 145, Internet Archive leaf 145](https://archive.org/details/specimenbookfrom00unse/page/n145/mode/1up) — 1889 US publication, public domain under the maximum historical 95-year term. Library of Congress scan hosted by Internet Archive; retained institutional metadata says the Library is unaware of copyright restrictions. Original native JP2 leaf; no modern digital typeface used. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
2. [GPO Job Division 1897, printed p. 38, leaf 85](https://archive.org/details/specimensofjobdi00unit/page/n85/mode/1up) — 1897 US publication, public domain by age. Historical scan and institutional metadata retained; no modern digital font used. Native JP2 page. [Rights basis](https://archive.org/metadata/specimensofjobdi00unit).
3. [GPO Job Division 1897, printed p. 39, leaf 87](https://archive.org/details/specimensofjobdi00unit/page/n87/mode/1up) — 1897 US publication, public domain by age. Historical scan and institutional metadata retained; no modern digital font used. Native JP2 page. [Rights basis](https://archive.org/metadata/specimensofjobdi00unit).
4. [ATF 1898, leaf 260](https://archive.org/details/deskbookofprinti00amer/page/n260/mode/1up) — 1898 US publication, public domain by age. Historical scan and institutional metadata retained; no modern digital font used. Native JP2 page. [Rights basis](https://archive.org/metadata/deskbookofprinti00amer).
5. [ATF Pacific Coast Blue Book (1896), Latin Antique, p. 405, archive leaf 409](https://archive.org/details/pacificcoastblue00amerrich/page/n409/mode/1up) — Original United States specimen, public domain by age. University of California Libraries copy, digitized by Internet Archive. [Rights basis](https://archive.org/metadata/pacificcoastblue00amerrich).
6. [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 295, printed page 287.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=295) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
7. [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 294, printed page 286.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=294) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build latin-antique-1889
python scripts/fontrevival.py check latin-antique-1889
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph latin-antique-1889 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
