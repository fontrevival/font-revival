# Cincinnati Initials Series 38 & 39 1882

Curled Celtic-style capitals issued by the Cincinnati foundry in matching initial series.

![Cincinnati Initials Series 38 & 39 1882 specimen](specimens/preview.png)

**1882 · Regular · Version 1.000 · 27 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/CincinnatiInitialsSeries38391882-Regular.otf) · [TTF](fonts/CincinnatiInitialsSeries38391882-Regular.ttf) · [WOFF2](web/CincinnatiInitialsSeries38391882-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Cincinnati Initials Series 38 & 39 1882"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the original foundry catalogue

**Foundry:** Cincinnati Type Foundry

**Observed:** Original printed p. 30b shows matching initials in two sizes. Series 38 shows twenty-four different capital letters and two forms of T. The larger Series 39 setting supplies I and J and the clearest impressions of their shared letters.

**Reconstructed:** Digital baseline, sidebearings and scale harmonise the cast sizes. The two original forms of T are kept separately.

## Sources

1. [Cincinnati Type Foundry, Fifteenth Book of Specimens (1882), p. 30b, Initials Series 38 and 39](https://archive.org/details/fifteenthbookofs00cincrich/page/n184/mode/1up) — Original 1882 Cincinnati publication, public domain by age. Bancroft Library copy in the Internet Archive. [Rights basis](https://archive.org/metadata/fifteenthbookofs00cincrich).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build cincinnati-initials-series-38-39-1882
python scripts/fontrevival.py check cincinnati-initials-series-38-39-1882
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph cincinnati-initials-series-38-39-1882 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
