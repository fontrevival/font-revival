# Octagon 1885

Caps and lowercase constructed from thin connecting strokes and clipped corners, with an original forward incline.

![Octagon 1885 specimen](specimens/preview.png)

**1885 · Regular · Version 1.000 · 78 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Octagon1885-Regular.otf) · [TTF](fonts/Octagon1885-Regular.ttf) · [WOFF2](web/Octagon1885-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Octagon 1885"`. Designed for display sizes.

## Design

**Designer:** William F. Capitain

**Foundry:** Marder, Luse & Co., Chicago

**Observed:** Both original cases, ten figures, Æ, Œ, æ, œ and directly witnessed marks in the 1885 design patent. Stronger commercial impressions supply six forms from the 1889 specimen.

**Reconstructed:** Digital alignment, spacing and optical-body harmonization. A straight apostrophe key maps to the original curved apostrophe.

## Sources

1. [William F. Capitain, United States Design Patent D16,105, May 26, 1885](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D016105) — United States design patent publication in the public domain by age. [Rights basis](https://patents.google.com/patent/USD16105S/en).
2. [Marder, Luse & Co. (1889), Octagon, printed p. 51](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080&seq=57) — United States catalogue published March 1889 in the public domain by age. New York Public Library copy. [Rights basis](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080).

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
