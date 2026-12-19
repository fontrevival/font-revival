# Cincinnati Roman No. 11 1882

A compact Cincinnati book Roman with documented small capitals and lining numerals.

![Cincinnati Roman No. 11 1882 specimen](specimens/preview.png)

**1882 · Regular · Version 1.001 · 68 characters · MIT or SIL OFL 1.1**

[OTF](fonts/CincinnatiRomanNo111882-Regular.otf) · [TTF](fonts/CincinnatiRomanNo111882-Regular.ttf) · [WOFF2](web/CincinnatiRomanNo111882-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Cincinnati Roman No. 11 1882"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the original foundry catalogue

**Foundry:** Cincinnati Type Foundry

**Observed:** The Small Pica No. 11 specimen on p. 2 supplies the complete explicit lowercase row. Its exact size on p. 13 prints every capital, small capital and figure. The original Roman text supplies punctuation. The separate Long Primer No. 11 table headed With German Accents on printed page 95 in the Cincinnati Type Foundry specimen of 1888 supplies ä, ö and ü.

**Reconstructed:** Digital baseline fitting, spacing and separation of contacts between neighboring impressions. The 1888 image loses the fine joins in the lowercase bases. Each printed pair of dots is aligned over the complete corresponding letter from the earlier setting.

## Sources

1. [Cincinnati Type Foundry, Fifteenth Book of Specimens (1882), p. 2, Small Pica No. 11](https://archive.org/details/fifteenthbookofs00cincrich/page/n32/mode/1up) — Original United States printing of 1882, public domain by age. Native Bancroft Library JP2 in Internet Archive. [Rights basis](https://archive.org/metadata/fifteenthbookofs00cincrich).
2. [Cincinnati Type Foundry, Fifteenth Book of Specimens (1882), p. 13, Small Pica No. 11](https://archive.org/details/fifteenthbookofs00cincrich/page/n43/mode/1up) — Original United States printing of 1882, public domain by age. Native Bancroft Library JP2 in Internet Archive. [Rights basis](https://archive.org/metadata/fifteenthbookofs00cincrich).
3. [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 133, printed page 95.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=133) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build cincinnati-roman-no-11-1882
python scripts/fontrevival.py check cincinnati-roman-no-11-1882
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph cincinnati-roman-no-11-1882 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
