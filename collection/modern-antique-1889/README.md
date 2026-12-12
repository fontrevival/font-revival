# Modern Antique 1889

Condensed display letters with sharp wedge serifs, narrow bowls and a compact historical lowercase.

![Modern Antique 1889 specimen](specimens/preview.png)

**1889 · Regular · Version 1.005 · 104 characters · MIT or SIL OFL 1.1**

[OTF](fonts/ModernAntique1889-Regular.otf) · [TTF](fonts/ModernAntique1889-Regular.ttf) · [WOFF2](web/ModernAntique1889-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Modern Antique 1889"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the consulted historical specimen

**Foundry:** Cincinnati Type Foundry (originator), Boston and Central Type Foundries (specimen sellers)

**Observed:** Directly traced characters: 124568ABCDEFGHIKLMNOPRSTUVWXYabcdeghiklmnorstuvwxy. Printed page 141, PDF page 147. Larger impressions anchor the master; smaller optical sizes supply additional characters. Crops are retained for separately labelled small-source reconstructions as well. Additional directly traced impressions supply 79 and Lindsay 1890 supplies 03p. Exact editions, pages, crops, scale anchors and cleanup are recorded in source/tracing.json and reference/specimen-restoration-sources.json. Native Cincinnati impressions in the American Type Founders Company Collective specimen supply original J and f. The matching Pacific p. 402 and Desk Book p. 245 give clearer Z and Q; both are also present in the Collective. The 48-point setting matches the Boston specimen and branches 1 and 11 in the later Desk Book. Palmer & Rey printed the lowercase z in Prize Composition by Harrison on PDF page 82 of the 1884 specimen and printed page 70 of the 1887 specimen. The digital outline uses the earlier impression, with straight edges fitted to the printing.

**Reconstructed:** Inferred companion letters and figures: jq. Punctuation and remaining symbols are new project drawings. Both historical cases are retained. Spacing and harmonisation of optical sizes are modern choices. The 1889 suffix dates the source, not a claim of first release.

## Sources

1. [Specimen book from the Boston type foundry (1889), Modern Antique; printed p. 141, one-based PDF page 147, Internet Archive leaf 147](https://archive.org/details/specimenbookfrom00unse/page/n147/mode/1up) — 1889 US publication, public domain under the maximum historical 95-year term. Library of Congress scan hosted by Internet Archive; retained institutional metadata says the Library is unaware of copyright restrictions. Original native JP2 leaf; no modern digital typeface used. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
2. [American Type Founders Company 1898, leaf 262](https://archive.org/details/deskbookofprinti00amer/page/n262/mode/1up) — 1898 US publication, public domain by age. Historical scan and institutional metadata retained; no modern digital font used. Native JP2 page. [Rights basis](https://archive.org/metadata/deskbookofprinti00amer).
3. [American Type Founders Company 1898, leaf 263](https://archive.org/details/deskbookofprinti00amer/page/n263/mode/1up) — 1898 US publication, public domain by age. Historical scan and institutional metadata retained; no modern digital font used. Native JP2 page. [Rights basis](https://archive.org/metadata/deskbookofprinti00amer).
4. [Specimen of printing types made by the Lindsay Type Foundry (1890), Modern Antique, unnumbered archive leaf 155](https://archive.org/details/specimenofprinti00lind/page/n155/mode/1up) — 1890 US publication, public domain by age. Native Library of Congress JP2 and the institutional rights record are retained. [Rights basis](https://archive.org/metadata/specimenofprinti00lind).
5. [American Type Founders Company Collective Specimen Book, Modern Antique Series, printed p. 468](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-smallpart-331-modern-antique-cincinnati-type-foundry-publicdomain.pdf#page=1) — United States publication from 1896, public domain by age. Unchanged native image from the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
6. [American Type Founders Company Collective Specimen Book, Modern Antique Series, printed p. 469](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-smallpart-331-modern-antique-cincinnati-type-foundry-publicdomain.pdf#page=2) — United States publication from 1896, public domain by age. Unchanged native image from the Garland facsimile. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
7. [American Type Founders Company Pacific Coast Blue Book, Modern Antique, printed p. 402, archive leaf 406](https://archive.org/details/pacificcoastblue00amerrich/page/n406/mode/1up) — United States publication from 1896, public domain by age. Original native JP2. [Rights basis](https://archive.org/metadata/pacificcoastblue00amerrich).
8. [Palmer & Rey, New Specimen Book, 1884, archive leaf n82, Modern Antique, PDF page 82](https://archive.org/details/newspecimenbook00palmrich/page/n82/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
9. [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n80, Modern Antique, printed page 70, PDF page 80](https://archive.org/details/thirdrevisedspec00palmrich/page/n80/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build modern-antique-1889
python scripts/fontrevival.py check modern-antique-1889
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph modern-antique-1889 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
