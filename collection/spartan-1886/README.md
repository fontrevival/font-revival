# Spartan 1886

Outlined capitals with round beads on the stems, curled terminals and a notched R.

![Spartan 1886 specimen](specimens/preview.png)

**1886 · Regular · Version 1.000 · 72 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/Spartan1886-Regular.otf) · [TTF](fonts/Spartan1886-Regular.ttf) · [WOFF2](web/Spartan1886-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Spartan 1886"`. Designed for display sizes.

## Design

**Designer:** William F. Capitain

**Foundry:** Marder, Luse & Co., Chicago

**Observed:** The complete capital alphabet, figures, dollar, ampersand and seven punctuation marks follow D17,013. The Chicago impression shows the interior line, projections and stem widths at four sizes.

**Reconstructed:** Restore thin strokes and the continuous line around the face using the large Chicago settings for weight. Level the rows and fit the letters digitally.

## Sources

1. [William F. Capitain, United States Design Patent D17,013, December 7, 1886](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D017013) — Original United States patent publication in the public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D017013).
2. [Marder, Luse & Co., Price List and Printers’ Purchasing Guide (1890), Spartan, printed p. 366](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=374) — University of Michigan copy. Public domain by age. HathiTrust lists the volume as public domain. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build spartan-1886
python scripts/fontrevival.py check spartan-1886
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph spartan-1886 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
