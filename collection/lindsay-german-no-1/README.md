# Lindsay German No. 1

A light Fraktur text face with curled capitals and the original long s and German ligatures.

![Lindsay German No. 1 specimen](specimens/preview.png)

**1890 · Regular · Version 1.000 · 82 characters · MIT or SIL OFL 1.1**

[OTF](fonts/LindsayGermanNo1-Regular.otf) · [TTF](fonts/LindsayGermanNo1-Regular.ttf) · [WOFF2](web/LindsayGermanNo1-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Lindsay German No. 1"`. Designed for display sizes.

## Design

**Designer:** Unrecorded

**Foundry:** Lindsay Type Foundry

**Observed:** Lindsay’s German No. 1 is shown in four historical bodies. The compatible ATF Pacific printing gives the complete character repertoire, including figures, umlauts and the separate German ligature sorts.

**Reconstructed:** Spacing, level baselines and the word space are editorial. The ordinary hyphen also enters the original Fraktur double hyphen. The visible printed characters and historical ligatures each have a recorded impression.

## Sources

1. [Lindsay Type Foundry, Specimen of Printing Types (1890), leaf 85, Brevier German No. 1](https://archive.org/details/specimenofprinti00lind/page/n85/mode/1up) — 1890 New York publication in the United States public domain. [Rights basis](https://www.loc.gov/item/unk83006726/).
2. [Lindsay Type Foundry, Specimen of Printing Types (1890), leaf 89, Long Primer German No. 1](https://archive.org/details/specimenofprinti00lind/page/n89/mode/1up) — 1890 New York publication in the United States public domain. [Rights basis](https://www.loc.gov/item/unk83006726/).
3. [American Type Founders Company, Pacific Coast Blue Book (1896), printed p. 538](https://archive.org/details/pacificcoastblue00amerrich/page/n542/mode/1up) — 1896 San Francisco publication in the United States public domain. [Rights basis](https://archive.org/metadata/pacificcoastblue00amerrich).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build lindsay-german-no-1
python scripts/fontrevival.py check lindsay-german-no-1
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph lindsay-german-no-1 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
