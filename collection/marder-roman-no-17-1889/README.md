# Marder Roman No. 17 1889

A compact book Roman sold in several original bodies by the Chicago Type Foundry.

![Marder Roman No. 17 1889 specimen](specimens/preview.png)

**1889 · Regular · Version 1.000 · 72 characters · MIT or SIL OFL 1.1**

[OTF](fonts/MarderRomanNo171889-Regular.otf) · [TTF](fonts/MarderRomanNo171889-Regular.ttf) · [WOFF2](web/MarderRomanNo171889-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Marder Roman No. 17 1889"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the original foundry catalogue

**Foundry:** Marder, Luse & Co., Chicago

**Observed:** The Bourgeois specimen on p. 17 prints the full capital and figure lines. The lowercase and punctuation are taken from its upright prose and verse. The clearer zero is from the adjacent Long Primer Roman No. 17.

**Reconstructed:** Digital alignment, spacing and separation of four ink contacts in the original capital chart.

## Sources

1. [Marder, Luse & Co. (1889), Bourgeois Roman No. 17, printed p. 17](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080&seq=23) — Original Chicago catalogue published March 1889. Public domain by age. New York Public Library copy. [Rights basis](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080).
2. [Marder, Luse & Co. (1889), Long Primer Roman No. 17, printed p. 18](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080&seq=24) — Original Chicago catalogue published March 1889. Public domain by age. New York Public Library copy. [Rights basis](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build marder-roman-no-17-1889
python scripts/fontrevival.py check marder-roman-no-17-1889
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph marder-roman-no-17-1889 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
