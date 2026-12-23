# Critic 1885

Fine-lined decorative capitals with offset serifs, curling bowls and tall alternate strokes.

![Critic 1885 specimen](specimens/preview.png)

**1885 · Regular · Version 1.001 · 69 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/Critic1885-Regular.otf) · [TTF](fonts/Critic1885-Regular.ttf) · [WOFF2](web/Critic1885-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Critic 1885"`. Designed for display sizes.

## Design

**Designer:** William F. Capitain

**Foundry:** Marder, Luse & Co., Chicago

**Observed:** Complete upright capitals and ten figures, assembled from named Marder, Luse & Co. specimens and Capitain’s original 1885 Critic patent. The 1890 specimen supplies B, C, D, G, K, M, O and the ampersand. The patent supplies J, X, Æ and Œ.

**Reconstructed:** Digital alignment and spacing between matching optical bodies. Lowercase keys map to the historical capitals.

## Sources

1. [William F. Capitain, United States Design Patent D16,122, June 2, 1885](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D016122) — United States design patent in the public domain by age. [Rights basis](https://patents.google.com/patent/USD16122S/en).
2. [Marder, Luse & Co. (1889), Critic, printed p. 47](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080&seq=53) — Public-domain United States specimen. Original embedded scan image retained. [Rights basis](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080).
3. [Marder, Luse & Co. (1890), Critic, printed p. 357](https://babel.hathitrust.org/cgi/pt?id=mdp.39015033790497&seq=365) — Public-domain United States specimen. Original embedded scan image retained. [Rights basis](https://babel.hathitrust.org/cgi/pt?id=mdp.39015033790497).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build critic-1885
python scripts/fontrevival.py check critic-1885
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph critic-1885 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
