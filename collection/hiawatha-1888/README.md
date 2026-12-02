# Hiawatha 1888

A mixed-case display face by William F. Capitain, with uncial curves and angular decorated capitals.

![Hiawatha 1888 specimen](specimens/preview.png)

**1888 · Regular · Version 1.000 · 74 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Hiawatha1888-Regular.otf) · [TTF](fonts/Hiawatha1888-Regular.ttf) · [WOFF2](web/Hiawatha1888-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Hiawatha 1888"`. Designed for display sizes.

## Design

**Designer:** William F. Capitain

**Foundry:** Marder, Luse & Co., Chicago

**Observed:** Both full letter cases, all ten figures, ampersand, dollar sign and the shown punctuation are directly traced from Capitain’s signed 1888 design patent. The named March 1889 Hiawatha specimen confirms the type identity.

**Reconstructed:** Digital alignment and spacing. The straight apostrophe key maps to the original curved apostrophe.

## Sources

1. [William F. Capitain, United States Design Patent D18,508, August 7, 1888](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D018508) — Original United States patent publication in the public domain by age. [Rights basis](https://patents.google.com/patent/USD18508S/en).
2. [Marder, Luse & Co. (1889), Hiawatha, printed p. 54](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080&seq=60) — March 1889 original held at the New York Public Library. Public domain by age. [Rights basis](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build hiawatha-1888
python scripts/fontrevival.py check hiawatha-1888
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph hiawatha-1888 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
