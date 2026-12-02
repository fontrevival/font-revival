# Marder Old Style No. 3 1889

Marder, Luse & Co.’s book old style with brisk bracketed serifs, long Q and ranging figures.

![Marder Old Style No. 3 1889 specimen](specimens/preview.png)

**1889 · Regular · Version 1.000 · 68 characters · MIT or SIL OFL 1.1**

[OTF](fonts/MarderOldStyleNo31889-Regular.otf) · [TTF](fonts/MarderOldStyleNo31889-Regular.ttf) · [WOFF2](web/MarderOldStyleNo31889-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Marder Old Style No. 3 1889"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the original foundry catalogue

**Foundry:** Marder, Luse & Co., Chicago

**Observed:** The original Pica records a complete separate capital and figure line and all but one lowercase letter in the prose. Long Primer Old Style No. 3 supplies original lowercase j in objects.

**Reconstructed:** Digital alignment, proportional spacing and adjustment between the two original matching optical bodies. A straight apostrophe key maps to the curved printed glyph.

## Sources

1. [Marder, Luse & Co. (1889), Pica Old Style No. 3, printed p. 26](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080&seq=32) — Original United States catalogue published March 1889, public domain by age. New York Public Library copy. [Rights basis](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080).
2. [Marder, Luse & Co. (1889), Long Primer Old Style No. 3, printed p. 24](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080&seq=30) — Original United States catalogue published March 1889, public domain by age. New York Public Library copy. [Rights basis](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build marder-old-style-no-3-1889
python scripts/fontrevival.py check marder-old-style-no-3-1889
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph marder-old-style-no-3-1889 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
