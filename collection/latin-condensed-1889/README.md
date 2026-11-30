# Latin Condensed 1889

A narrow display Roman with wedge serifs, upright shading and a descending curled Q.

![Latin Condensed 1889 specimen](specimens/preview.png)

**1889 · Regular · Version 1.001 · 69 characters · MIT or SIL OFL 1.1**

[OTF](fonts/LatinCondensed1889-Regular.otf) · [TTF](fonts/LatinCondensed1889-Regular.ttf) · [WOFF2](web/LatinCondensed1889-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Latin Condensed 1889"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the consulted historical specimens

**Foundry:** Boston and Central Type Foundries

**Observed:** All capitals, lowercase and figures trace to the 24-point Latin Condensed alphabet in the United States Government Printing Office’s 1897 Job Division specimen. Boston’s 1889 showing supplies the dollar sign and right apostrophe. Ryan’s 1894 specimen supplies the period, comma and hyphen. The 72-point Pony specimen supplies the current E and F outlines.

**Reconstructed:** Digital spacing and line metrics are provided for the traced impressions. The straight apostrophe key shares the observed right apostrophe outline. Every other non-space character has its own directly traced impression.

## Sources

1. [Boston Type Foundry specimen (1889), Latin Condensed, printed p. 142, archive leaf 148](https://archive.org/details/specimenbookfrom00unse/page/n148/mode/1up) — 1889 United States publication, public domain by age. Library of Congress contributed the scan and reports no known copyright restrictions. Original archived JP2 member retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
2. [Specimens of the Job Division, Government Printing Office (1897), Latin Condensed, printed p. 40, archive leaf 89](https://archive.org/details/specimensofjobdi00unit/page/n89/mode/1up) — 1897 United States publication, public domain by age. Scan and edition provenance are recorded in the archived item metadata. Original archived JP2 member retained. [Rights basis](https://archive.org/metadata/specimensofjobdi00unit).
3. [Ryan, Latest standard faces of type (1894), Latin Condensed, printed p. 180, archive leaf 186](https://archive.org/details/lateststandardfa00ryan/page/n186/mode/1up) — 1894 United States publication, public domain by age. Scan and edition provenance are recorded in the archived item metadata. Original archived JP2 member retained. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
4. [Barnhart Bros. & Spindler, Pony Specimen Book and Price List (1893–94), printed p. 153](https://books.google.com/books?id=WQdQAAAAYAAJ&pg=PA153) — 1893–94 US publication, public domain by age. New York Public Library copy digitized by Google. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348530).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build latin-condensed-1889
python scripts/fontrevival.py check latin-condensed-1889
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph latin-condensed-1889 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
