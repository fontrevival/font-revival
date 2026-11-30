# Dearborn Initials 1893

Period swash capitals sold as a separate set of initials.

![Dearborn Initials 1893 specimen](specimens/preview.png)

**1893 · Regular · Version 1.000 · 27 characters · MIT or SIL OFL 1.1**

[OTF](fonts/DearbornInitials1893-Regular.otf) · [TTF](fonts/DearbornInitials1893-Regular.ttf) · [WOFF2](web/DearbornInitials1893-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Dearborn Initials 1893"`. Designed for display sizes.

## Design

**Designer:** Original designer unidentified

**Foundry:** Barnhart Brothers & Spindler

**Observed:** Pony pp. 298–299 show the separately sold swash initials. The later Barnhart Book No. 9 p. 749 prints the matching complete 24-point alphabet and a second partial set in 36 point.

**Reconstructed:** Vector paths follow the independently impressed initial sorts. Letter positions, word space and bearings are digital metrics.

## Sources

1. [Barnhart Brothers & Spindler, Specimen Book No. 9, p. 749, complete Dearborn Initials table](https://archive.org/details/bookoftypespecim00barnrich/page/749/mode/1up) — Original United States foundry impressions. Historical publication in the public domain. [Rights basis](https://archive.org/details/bookoftypespecim00barnrich).
2. [Pony Specimen Book and Price List (1893–1894), p. 298, Dearborn](https://books.google.com.au/books?id=WQdQAAAAYAAJ&focus=viewport&pg=PA298) — Original United States foundry impressions. Historical publication in the public domain. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
3. [Pony Specimen Book and Price List (1893–1894), p. 299, Dearborn](https://books.google.com.au/books?id=WQdQAAAAYAAJ&focus=viewport&pg=PA299) — Original United States foundry impressions. Historical publication in the public domain. [Rights basis](https://catalog.hathitrust.org/Record/008609009).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build dearborn-initials-1893
python scripts/fontrevival.py check dearborn-initials-1893
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph dearborn-initials-1893 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
