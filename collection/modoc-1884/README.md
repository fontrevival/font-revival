# Modoc 1884

A light ornamental face with long hooked terminals, alternating round and angular shapes, and decorated uppercase strokes.

![Modoc 1884 specimen](specimens/preview.png)

**1884 · Regular · Version 1.001 · 69 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Modoc1884-Regular.otf) · [TTF](fonts/Modoc1884-Regular.ttf) · [WOFF2](web/Modoc1884-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Modoc 1884"`. Designed for display sizes.

## Design

**Designer:** John Graham

**Foundry:** Marder, Luse & Co., Chicago Type Foundry

**Observed:** Complete uppercase and lowercase alphabets, lining and descending figures, witnessed punctuation and AE/OE ligatures. Most sorts come from the original Marder showing and the matching Ryan and American Type Founders Company Pacific specimens. US design patent D15,237 supplies rare letters and symbols. Palmer & Rey’s 1887 specimen supplies the capital O in GROWN and the figure 5 beside “of azure blue” on page 142.

**Reconstructed:** Digital word space, outline scaling and proportional spacing. The source recipes retain historical terminal shapes and descenders.

## Sources

1. [John Graham, US design patent D15,237, August 12, 1884](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D015237) — Nineteenth-century U.S. design patent. Public domain as a federal record and by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D015237).
2. [D15,237 original native printing plate](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D015237) — Nineteenth-century U.S. design patent. Public domain as a federal record and by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D015237).
3. [American Type Founders Company Pacific Coast Blue Book (1896), Modoc, p. 499, archive leaf 503](https://archive.org/details/pacificcoastblue00amerrich/page/n503/mode/1up) — Nineteenth-century U.S. specimen in the public domain. University of California Libraries. Internet Archive digitization. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich/page/n503/mode/1up).
4. [John Ryan Foundry (1894), Modoc, p. 112, archive leaf 118](https://archive.org/details/lateststandardfa00ryan/page/n118/mode/1up) — Nineteenth-century U.S. specimen in the public domain. Internet Archive digitization. [Rights basis](https://archive.org/details/lateststandardfa00ryan/page/n118/mode/1up).
5. [Marder, Luse & Co., Abridged Specimen (1889), Modoc, p. 62, PDF p. 68](https://www.galleyrack.com/images/artifice/letters/press/noncomptype/typography/marder-luse/marder-luse-1889-hathi-nyp-33433000824080-png.pdf#page=68) — Nineteenth-century U.S. specimen in the public domain. New York Public Library copy. Lossless extraction of a native Hathi image. [Rights basis](https://www.galleyrack.com/images/artifice/letters/press/noncomptype/typography/marder-luse/marder-luse-1889-hathi-nyp-33433000824080-png.pdf#page=68).
6. [Marder, Luse & Co., Price List and Printers’ Purchasing Guide (1890), Modoc, p. 363, PDF p. 371](https://www.galleyrack.com/images/artifice/letters/press/noncomptype/typography/marder-luse/marder-luse-1890-hathi-mich-39015033790497-png.pdf#page=371) — Nineteenth-century U.S. specimen in the public domain. University of Michigan copy. Lossless extraction of a native Hathi image. [Rights basis](https://www.galleyrack.com/images/artifice/letters/press/noncomptype/typography/marder-luse/marder-luse-1890-hathi-mich-39015033790497-png.pdf#page=371).
7. [Palmer & Rey, Third Revised Specimen Book, 1887. Modoc, printed page 142, PDF page 152.](https://archive.org/details/thirdrevisedspec00palmrich/page/n152/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build modoc-1884
python scripts/fontrevival.py check modoc-1884
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph modoc-1884 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
