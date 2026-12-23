# Mentor 1882

Carl Müller’s bold capitals with split serifs and a fine detached shadow.

![Mentor 1882 specimen](specimens/preview.png)

**1882 · Regular · Version 1.000 · 78 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/Mentor1882-Regular.otf) · [TTF](fonts/Mentor1882-Regular.ttf) · [WOFF2](web/Mentor1882-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Mentor 1882"`. Designed for display sizes.

## Design

**Designer:** Carl Müller

**Foundry:** Marder, Luse & Co., Chicago

**Observed:** D12,796 gives the complete capitals, Æ and Œ, figures and marks. The printed pages show the fine parallel strokes below and to the right of the letters.

**Reconstructed:** Redraw the detached shade where it fades in the patent. The interruptions follow the two commercial printings. The reconstruction of faint shadows on the punctuation follows the letters. Spacing and pair adjustments are editorial.

## Sources

1. [Carl Müller, United States Design Patent D12,796, February 28, 1882](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D012796) — Original United States patent publication in the public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D012796).
2. [Marder, Luse & Co., Price List and Printers’ Purchasing Guide (1890), Mentor, printed p. 367](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=375) — University of Michigan copy. Public domain by age. HathiTrust lists the volume as public domain. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
3. [Palmer & Rey, Third Revised Specimen Book (1887), Mentor, printed p. 166](https://archive.org/details/thirdrevisedspec00palmrich/page/n176/mode/1up) — United States publication of 1887 in the public domain by age. Original scan at the Internet Archive. [Rights basis](https://archive.org/metadata/thirdrevisedspec00palmrich).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build mentor-1882
python scripts/fontrevival.py check mentor-1882
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph mentor-1882 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
