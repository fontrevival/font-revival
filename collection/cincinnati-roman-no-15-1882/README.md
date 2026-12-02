# Cincinnati Roman No. 15 1882

The Cincinnati Broadguage Series No. 15 Roman, with generous lowercase proportions and original small capitals.

![Cincinnati Roman No. 15 1882 specimen](specimens/preview.png)

**1882 · Regular · Version 1.000 · 65 characters · MIT or SIL OFL 1.1**

[OTF](fonts/CincinnatiRomanNo151882-Regular.otf) · [TTF](fonts/CincinnatiRomanNo151882-Regular.ttf) · [WOFF2](web/CincinnatiRomanNo151882-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Cincinnati Roman No. 15 1882"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the original foundry catalogue

**Foundry:** Cincinnati Type Foundry

**Observed:** The Bourgeois No. 15 specimen on p. 6 supplies the complete explicit lowercase row. Its exact size on p. 11 prints every capital, small capital and figure. The original Roman text supplies punctuation.

**Reconstructed:** Digital baseline fitting, spacing and separation of contacts between neighboring impressions.

## Sources

1. [Cincinnati Type Foundry, Fifteenth Book of Specimens (1882), p. 6, Bourgeois No. 15](https://archive.org/details/fifteenthbookofs00cincrich/page/n36/mode/1up) — Original United States printing of 1882, public domain by age. Native Bancroft Library JP2 in Internet Archive. [Rights basis](https://archive.org/metadata/fifteenthbookofs00cincrich).
2. [Cincinnati Type Foundry, Fifteenth Book of Specimens (1882), p. 11, Bourgeois No. 15](https://archive.org/details/fifteenthbookofs00cincrich/page/n41/mode/1up) — Original United States printing of 1882, public domain by age. Native Bancroft Library JP2 in Internet Archive. [Rights basis](https://archive.org/metadata/fifteenthbookofs00cincrich).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build cincinnati-roman-no-15-1882
python scripts/fontrevival.py check cincinnati-roman-no-15-1882
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph cincinnati-roman-no-15-1882 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
