# Lithotint 1888

Wavy display letters with a fine horizontal tint, a close black shadow and curling tails.

![Lithotint 1888 specimen](specimens/preview.png)

**1888 · Regular · Version 1.000 · 74 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Lithotint1888-Regular.otf) · [TTF](fonts/Lithotint1888-Regular.ttf) · [WOFF2](web/Lithotint1888-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Lithotint 1888"`. Designed for display sizes.

## Design

**Designer:** William F. Capitain

**Foundry:** Marder, Luse & Co., Chicago

**Observed:** The signed design sheet shows both alphabets, figures, ten marks, a second e, n and s, and three logotypes. The Chicago, Ryan and American Type Founders Company impressions show the tint and the shade at working sizes.

**Reconstructed:** Redraw broken contours, restore the interrupted rules at the pitch of the large settings and sweep the shadow along the diagonal. Level each setting while keeping the stepped heights of the figures.

## Sources

1. [William F. Capitain, United States Design Patent D18,613, September 18, 1888](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D018613) — Original United States patent publication in the public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D018613).
2. [Marder, Luse & Co., Price List and Printers’ Purchasing Guide (1890), Lithotint, printed p. 343](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=351) — University of Michigan copy. Public domain by age. HathiTrust lists the volume as public domain. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
3. [Abridged Specimen Book of Printing Type from Marder, Luse & Co., Type Founders, Chicago, Ill., 1889. New York Public Library copy, HathiTrust page 64, printed page 58.](https://hdl.handle.net/2027/nyp.33433000824080?urlappend=%3Bseq=64) — Original United States printing published in Chicago in 1889. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000824080).
4. [John Ryan, Latest and Standard Faces in Type (1894), Lithotint, printed p. 85](https://archive.org/details/lateststandardfa00ryan/page/n91/mode/1up) — Original United States edition published in 1894, public domain by age. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
5. [American Type Founders Company, Pacific Coast Blue Book (1896), Lithotint, printed p. 502](https://archive.org/details/pacificcoastblue00amerrich/page/n506/mode/1up) — Original United States edition published in 1896, public domain by age. [Rights basis](https://archive.org/metadata/pacificcoastblue00amerrich).
6. [American Type Founders Company, Specimens of Type (Philadelphia, 1896), Lithotint Series, printed p. 474, historical part 21, PDF page 2.](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-21-publicdomain.pdf#page=2) — United States publication of 1896, public domain by age. Native historical page in the Garland facsimile digitized by CircuitousRoot. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build lithotint-1888
python scripts/fontrevival.py check lithotint-1888
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph lithotint-1888 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
