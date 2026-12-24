# Marder Luse Piece Fractions 1890

Composing figures for stacked fractions, with a choice of bars above or below the numerals.

![Marder Luse Piece Fractions 1890 specimen](specimens/preview.png)

**1890 · Regular · Version 1.000 · 12 characters · MIT or SIL OFL 1.1**

[OTF](fonts/MarderLusePieceFractions1890-Regular.otf) · [TTF](fonts/MarderLusePieceFractions1890-Regular.ttf) · [WOFF2](web/MarderLusePieceFractions1890-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Marder Luse Piece Fractions 1890"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the specimen

**Foundry:** Marder, Luse & Co., Chicago

**Observed:** Page 478 shows all ten figures plain and with bars. The Bourgeois example has bars below the digits. The other five examples have bars above.

**Reconstructed:** The largest plain row supplies the proportions. Repeated figures supply broken strokes. The rules follow a common straight line on the half-em cells. Their thickness and clearance are approximate.

## Sources

1. [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 488, printed page 478.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=488) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build marder-luse-piece-fractions-1890
python scripts/fontrevival.py check marder-luse-piece-fractions-1890
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph marder-luse-piece-fractions-1890 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
