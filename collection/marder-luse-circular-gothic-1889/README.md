# Marder Luse Circular Gothic 1889

A light, forward-sloping Gothic with a low V-shaped bar crossing A and H, a hooked Q and a long final stroke on n.

![Marder Luse Circular Gothic 1889 specimen](specimens/preview.png)

**1889 · Regular · Version 1.001 · 76 characters · MIT or SIL OFL 1.1**

[OTF](fonts/MarderLuseCircularGothic1889-Regular.otf) · [TTF](fonts/MarderLuseCircularGothic1889-Regular.ttf) · [WOFF2](web/MarderLuseCircularGothic1889-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Marder Luse Circular Gothic 1889"`. Designed for display sizes.

## Design

**Designer:** William F. Capitain

**Foundry:** Marder, Luse & Co., Chicago

**Observed:** The Chicago specimen sets Circular Gothic in five sizes. The A in COMPANY and the H in TELEPHONE extend below the line. Palmer & Rey show the same broad W and rounded terminals. William F. Capitain’s drawing shows two forms of H and M and the paired vowels. The five sizes recur on page 355 of the Chicago guide for 1890. The larger figures in 475 and both forms of K are particularly clear.

**Reconstructed:** The Chicago specimens supply 44 outlines from 1889 and eight from 1890. Palmer & Rey supply eight and the signed patent drawing supplies fifteen, including X, Z, j and q. The space, spacing pairs, baseline alignment and allowances for curved letters are editorial. The question mark follows the separation of the dot in the drawing.

## Sources

1. [Abridged Specimen Book of Printing Type from Marder, Luse & Co., Type Founders, Chicago, Ill., 1889. New York Public Library copy, HathiTrust page 55, printed page 49.](https://hdl.handle.net/2027/nyp.33433000824080?urlappend=%3Bseq=55) — Original United States printing published in Chicago in 1889. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000824080).
2. [Palmer & Rey, Third Revised Specimen Book, 1887. Circular Gothic, printed page 95, PDF page 105.](https://archive.org/details/thirdrevisedspec00palmrich/page/n105/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
3. [William F. Capitain, Font of Printing Type. United States design patent 16,102, May 26, 1885, drawing on page 1.](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D016102) — Original United States patent drawing published in 1885. The drawing is in the public domain in the United States. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D016102).
4. [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 363, printed page 355.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=363) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build marder-luse-circular-gothic-1889
python scripts/fontrevival.py check marder-luse-circular-gothic-1889
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph marder-luse-circular-gothic-1889 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
