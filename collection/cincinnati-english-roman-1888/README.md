# Cincinnati English Roman 1888

A compact book roman with a looped Q, a curled foot on the R and separately cut small capitals.

![Cincinnati English Roman 1888 specimen](specimens/preview.png)

**1888 · Regular · Version 1.000 · 66 characters · MIT or SIL OFL 1.1**

[OTF](fonts/CincinnatiEnglishRoman1888-Regular.otf) · [TTF](fonts/CincinnatiEnglishRoman1888-Regular.ttf) · [WOFF2](web/CincinnatiEnglishRoman1888-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Cincinnati English Roman 1888"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the foundry specimen

**Foundry:** Cincinnati Type Foundry

**Observed:** On page 17 the Cincinnati Type Foundry printed two related settings, English No. 2 and Three-Line Nonpareil No. 4. Both include complete alphabets, small capitals and lining figures. The Latin text shows the joined ff in effrenata and the æ in præsidium.

**Reconstructed:** One scalable family combines the two settings. English supplies M, N, W, 4, the question mark and small capital B. The larger setting supplies the rest. Separation of touching serifs, alignment, side bearings, the shared digit width and kerning are editorial.

## Sources

1. [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 55, printed page 17.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=55) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
2. [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 55, Google PDF page 56, image 405, printed page 17.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=55) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build cincinnati-english-roman-1888
python scripts/fontrevival.py check cincinnati-english-roman-1888
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph cincinnati-english-roman-1888 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
