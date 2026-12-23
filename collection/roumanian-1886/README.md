# Roumanian 1886

Wide capitals with curved sides, pointed bowls and a fine line of shadow below and to the right.

![Roumanian 1886 specimen](specimens/preview.png)

**1886 · Regular · Version 1.000 · 74 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/Roumanian1886-Regular.otf) · [TTF](fonts/Roumanian1886-Regular.ttf) · [WOFF2](web/Roumanian1886-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Roumanian 1886"`. Designed for display sizes.

## Design

**Designer:** William F. Capitain

**Foundry:** Marder, Luse & Co., Chicago

**Observed:** D17,004 shows all the capitals, ten figures and ten marks. Two Chicago specimens show how the shadow meets each bowl and where the fine line ends on the stems.

**Reconstructed:** Redraw the thin line around the shifted edge, restoring faint sections on the figures and punctuation. Level the rows and adjust the spacing for digital setting.

## Sources

1. [William F. Capitain, United States Design Patent D17,004, November 30, 1886](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D017004) — Original United States patent publication in the public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D017004).
2. [Marder, Luse & Co., Price List and Printers’ Purchasing Guide (1890), Roumanian, printed p. 368](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=376) — University of Michigan copy. Public domain by age. HathiTrust lists the volume as public domain. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
3. [Abridged Specimen Book of Printing Type from Marder, Luse & Co., Type Founders, Chicago, Ill., 1889. New York Public Library copy, HathiTrust page 69, printed page 63.](https://hdl.handle.net/2027/nyp.33433000824080?urlappend=%3Bseq=69) — Original United States printing published in Chicago in 1889. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000824080).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build roumanian-1886
python scripts/fontrevival.py check roumanian-1886
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph roumanian-1886 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
