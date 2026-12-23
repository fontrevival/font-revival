# Utopian 1887

Fine curled display letters with high-set lowercase, mortised capitals and a diagonal word for “and”.

![Utopian 1887 specimen](specimens/preview.png)

**1887 · Regular · Version 1.000 · 74 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Utopian1887-Regular.otf) · [TTF](fonts/Utopian1887-Regular.ttf) · [WOFF2](web/Utopian1887-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Utopian 1887"`. Designed for display sizes.

## Design

**Designer:** William F. Capitain

**Foundry:** Marder, Luse & Co., Chicago

**Observed:** The signed design sheet shows both alphabets, the figures, ten marks, four alternate letters and the joined Ch, Th and diagonal “and”. The two Chicago settings show the mortised letters at work and supply three further forms.

**Reconstructed:** Rebuild fine lines at consistent weight from the drawing and the large printed impressions. Level the rows and set the lowercase baseline above the foot of the capitals. Fit the digital pairs to approximate mortised type.

## Sources

1. [William F. Capitain, United States Design Patent D17,629, August 16, 1887](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D017629) — Original United States patent publication in the public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D017629).
2. [Marder, Luse & Co., Price List and Printers’ Purchasing Guide (1890), Utopian, printed p. 339](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=347) — University of Michigan copy. Public domain by age. HathiTrust lists the volume as public domain. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
3. [Abridged Specimen Book of Printing Type from Marder, Luse & Co., Type Founders, Chicago, Ill., 1889. New York Public Library copy, HathiTrust page 59, printed page 53.](https://hdl.handle.net/2027/nyp.33433000824080?urlappend=%3Bseq=59) — Original United States printing published in Chicago in 1889. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000824080).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build utopian-1887
python scripts/fontrevival.py check utopian-1887
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph utopian-1887 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
