# Cincinnati Roman No. 13 1888

An old-style book roman with a loop in the tail of Q, a descending J and figures that rise and fall among the lowercase letters.

![Cincinnati Roman No. 13 1888 specimen](specimens/preview.png)

**1888 · Regular · Version 1.000 · 70 characters · MIT or SIL OFL 1.1**

[OTF](fonts/CincinnatiRomanNo131888-Regular.otf) · [TTF](fonts/CincinnatiRomanNo131888-Regular.ttf) · [WOFF2](web/CincinnatiRomanNo131888-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Cincinnati Roman No. 13 1888"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the foundry specimen

**Foundry:** Cincinnati Type Foundry

**Observed:** The Cincinnati Type Foundry printed Long Primer No. 13 with German accents on page 95. The chart includes the capital and lowercase alphabets, ä, ö, ü and old-style figures. Pages 6 and 9 show the same design in English and Latin.

**Reconstructed:** The German chart and text supply most capitals, all ten figures and the accented letters. The English passage and Latin text supply clearer impressions of several letters, including the looped Q. Straight joins restore measured gaps between surviving ends of thin strokes. The alignment, spacing and kerning are editorial.

## Sources

1. [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 133, printed page 95.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=133) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
2. [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 44, printed page 6.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=44) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
3. [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 47, printed page 9.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=47) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build cincinnati-roman-no-13-1888
python scripts/fontrevival.py check cincinnati-roman-no-13-1888
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph cincinnati-roman-no-13-1888 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
