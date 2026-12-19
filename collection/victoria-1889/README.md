# Victoria 1889

Flared display capitals with pointed terminals, unusual bowls and a low decorative M.

![Victoria 1889 specimen](specimens/preview.png)

**1889 · Regular · Version 1.003 · 105 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/Victoria1889-Regular.otf) · [TTF](fonts/Victoria1889-Regular.ttf) · [WOFF2](web/Victoria1889-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Victoria 1889"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the consulted historical specimen

**Foundry:** Boston and Central Type Foundries

**Observed:** Directly sampled characters: 0124568ABCDEFGHIKLMNOPQRSTUWX£. See source/tracing.json for individual native crops; larger impressions anchor the master and smaller ones supply missing sorts. Additional directly traced impressions supply 379Y. Exact editions, pages, crops, scale anchors and cleanup are recorded in source/tracing.json and reference/specimen-restoration-sources.json. The Cincinnati Type Foundry printed J in JOURNEYINGS, V in LOVES, Z in GAZETTEER on page 120 of its 1888 compact edition.

**Reconstructed:** The smaller W is repaired from an observed impression. Punctuation and remaining symbols are project drawings. Lowercase input maps to the capitals. The historical date refers to the Boston specimen. The Cincinnati forms follow measured outlines with stroke weights fitted to the display master. All advances are preserved.

## Sources

1. [Specimen book from the Boston type foundry (1889), Victoria; printed p. 186, one-based PDF page 192, Internet Archive leaf 192](https://archive.org/details/specimenbookfrom00unse/page/n192/mode/1up) — 1889 US publication, public domain under the maximum historical 95-year term. Library of Congress scan hosted by Internet Archive; retained institutional metadata says the Library is unaware of copyright restrictions. Original native JP2 leaf; no modern digital typeface used. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
2. [Specimen book from the Boston type foundry (1889), Atlanta; printed p. 187, one-based PDF page 193, Internet Archive leaf 193 (related design retained for comparison)](https://archive.org/details/specimenbookfrom00unse/page/n193/mode/1up) — 1889 US publication, public domain under the maximum historical 95-year term. Library of Congress scan hosted by Internet Archive; retained institutional metadata says the Library is unaware of copyright restrictions. Original native JP2 leaf; no modern digital typeface used. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
3. [American Type Founders Company 1898, leaf 438](https://archive.org/details/deskbookofprinti00amer/page/n438/mode/1up) — 1898 US publication, public domain by age. Historical scan and institutional metadata retained; no modern digital font used. Native JP2 page. [Rights basis](https://archive.org/metadata/deskbookofprinti00amer).
4. [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 346, printed page 120.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=346) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build victoria-1889
python scripts/fontrevival.py check victoria-1889
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph victoria-1889 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
