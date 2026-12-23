# Banquet 1889

A fine-lined display face by William F. Capitain, with long curling capitals, shaded stems and a joined th.

![Banquet 1889 specimen](specimens/preview.png)

**1889 · Regular · Version 1.000 · 74 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Banquet1889-Regular.otf) · [TTF](fonts/Banquet1889-Regular.ttf) · [WOFF2](web/Banquet1889-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Banquet 1889"`. Designed for display sizes.

## Design

**Designer:** William F. Capitain

**Foundry:** Marder, Luse & Co., Chicago

**Observed:** Both complete alphabets, the figures, signs, punctuation and th ligature follow the signed 1889 patent sheet. The Chicago and John Ryan specimens supply eleven shorter capitals and four lowercase alternatives.

**Reconstructed:** Pen curves redrawn across broken edges, baseline placement, word spacing and contextual kerning. The straight apostrophe key shares the original curved form.

## Sources

1. [William F. Capitain, United States Design Patent D19,380, October 29, 1889](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D019380) — Original United States patent publication in the public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D019380).
2. [Marder, Luse & Co., Price List and Printers’ Purchasing Guide (1890), Banquet, printed p. 348](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=356) — University of Michigan copy. Public domain by age. HathiTrust lists the volume as public domain. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
3. [Marder, Luse & Co., Title page (1890), scan 7](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=7) — University of Michigan copy. Public domain by age. HathiTrust lists the volume as public domain. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
4. [Marder, Luse & Co., Specimens of Printing Types (1890), scan 185](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=185) — University of Michigan copy. Public domain by age. HathiTrust lists the volume as public domain. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
5. [Latest and Standard Faces in Type, printed p. 90](https://archive.org/details/lateststandardfa00ryan/page/n96/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build banquet-1889
python scripts/fontrevival.py check banquet-1889
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph banquet-1889 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
