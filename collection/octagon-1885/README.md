# Octagon 1885

Thin straight strokes, cut corners and a backward incline, with crossed diagonals in M and W.

![Octagon 1885 specimen](specimens/preview.png)

**1885 · Regular · Version 1.001 · 78 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Octagon1885-Regular.otf) · [TTF](fonts/Octagon1885-Regular.ttf) · [WOFF2](web/Octagon1885-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Octagon 1885"`. Designed for display sizes.

## Design

**Designer:** William F. Capitain

**Foundry:** Marder, Luse & Co., Chicago

**Observed:** Both cases, paired vowels, figures and marks from the original design patent. Palmer & Rey’s Octagon Inclined and the 1889 and 1890 Chicago books show the working proportions. The 1890 page specifies common top and bottom lines.

**Reconstructed:** Redraw the centre lines between measured corners. Restore a consistent stroke and the angle of the stems. Keep the digital advances. The keyboard apostrophe selects the printed curved mark.

## Sources

1. [William F. Capitain, United States Design Patent D16,105, May 26, 1885](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D016105) — United States design patent publication in the public domain by age. [Rights basis](https://patents.google.com/patent/USD16105S/en).
2. [Marder, Luse & Co. (1889), Octagon, printed p. 51](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080&seq=57) — United States catalogue published March 1889 in the public domain by age. New York Public Library copy. [Rights basis](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080).
3. [Palmer & Rey, Third Revised Specimen Book (1887), Octagon Inclined, printed p. 162](https://archive.org/details/thirdrevisedspec00palmrich/page/n172/mode/1up) — United States publication of 1887 in the public domain by age. Original scan at the Internet Archive. [Rights basis](https://archive.org/metadata/thirdrevisedspec00palmrich).
4. [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 362, printed page 354.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=362) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build octagon-1885
python scripts/fontrevival.py check octagon-1885
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph octagon-1885 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
