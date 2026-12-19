# Cincinnati Roman No. 8 1882

A named Cincinnati book Roman with original small capitals and lining figures.

![Cincinnati Roman No. 8 1882 specimen](specimens/preview.png)

**1882 · Regular · Version 1.001 · 70 characters · MIT or SIL OFL 1.1**

[OTF](fonts/CincinnatiRomanNo81882-Regular.otf) · [TTF](fonts/CincinnatiRomanNo81882-Regular.ttf) · [WOFF2](web/CincinnatiRomanNo81882-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Cincinnati Roman No. 8 1882"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the original foundry catalogue

**Foundry:** Cincinnati Type Foundry

**Observed:** Pica No. 8 supplies the lowercase alphabet on printed p. 2. The complete uppercase, small-cap and figure rows are printed at exactly the same body on p. 14. The Roman text on those two pages supplies the observed punctuation. The separate Long Primer No. 8 table headed With German Accents on printed page 95 in the Cincinnati Type Foundry specimen of 1888 supplies ä, ö and ü.

**Reconstructed:** Digital spacing and alignment across the original proof lines. Narrow contacts between abutting letters were separated at the original impressions. The 1888 image loses the fine joins in the lowercase bases. Each printed pair of dots is aligned over the complete corresponding letter from the earlier setting.

## Sources

1. [Cincinnati Type Foundry, Fifteenth Book of Specimens (1882), printed p. 2, Pica No. 8](https://archive.org/details/fifteenthbookofs00cincrich/page/n32/mode/1up) — Original 1882 Cincinnati publication, public domain by age. Bancroft Library copy and unaltered Internet Archive JP2. [Rights basis](https://archive.org/metadata/fifteenthbookofs00cincrich).
2. [Cincinnati Type Foundry, Fifteenth Book of Specimens (1882), printed p. 14, Pica No. 8](https://archive.org/details/fifteenthbookofs00cincrich/page/n44/mode/1up) — Original 1882 Cincinnati publication, public domain by age. Bancroft Library copy and unaltered Internet Archive JP2. [Rights basis](https://archive.org/metadata/fifteenthbookofs00cincrich).
3. [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 133, printed page 95.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=133) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build cincinnati-roman-no-8-1882
python scripts/fontrevival.py check cincinnati-roman-no-8-1882
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph cincinnati-roman-no-8-1882 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
