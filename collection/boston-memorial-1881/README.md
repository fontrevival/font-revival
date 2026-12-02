# Boston Memorial 1881

Ornamental blackletter with rounded wedge terminals and fine diagonal strokes across the counters.

![Boston Memorial 1881 specimen](specimens/preview.png)

**1881 · Regular · Version 1.000 · 71 characters · MIT or SIL OFL 1.1**

[OTF](fonts/BostonMemorial1881-Regular.otf) · [TTF](fonts/BostonMemorial1881-Regular.ttf) · [WOFF2](web/BostonMemorial1881-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Boston Memorial 1881"`. Designed for display sizes.

## Design

**Designer:** John K. Rogers

**Foundry:** Boston Type Foundry

**Observed:** The 1881 U.S. design patent drawing shows complete capitals, lowercase and figures, plus seven punctuation and currency sorts and the ampersand. The Boston Type Foundry names the matching face Memorial on p. 201 of its 1889 specimen.

**Reconstructed:** Contours are directly traced from the official patent drawing. Spacing and vertical registration use consistent digital metrics.

## Sources

1. [John K. Rogers, U.S. Design Patent No. 12,121, January 11, 1881, drawing sheet](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D012121) — Public-domain 1881 U.S. design patent. Bilevel drawing image extracted from the USPTO PDF without resizing. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D012121).
2. [Boston Type Foundry, Specimen Book (1889), Memorial, printed p. 201](https://archive.org/details/specimenbookfrom00unse/page/n207/mode/1up) — Original 1889 US foundry specimen, public domain by age. Library of Congress native JP2 scan. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build boston-memorial-1881
python scripts/fontrevival.py check boston-memorial-1881
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph boston-memorial-1881 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
