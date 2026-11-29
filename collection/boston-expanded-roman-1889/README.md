# Boston Expanded Roman 1889

An unusually wide Roman with fine cross strokes, robust verticals and tapered serifs, observed in a wood-type stock table.

![Boston Expanded Roman 1889 specimen](specimens/preview.png)

**1889 · Regular · Version 1.000 · 79 characters · MIT or SIL OFL 1.1**

[OTF](fonts/BostonExpandedRoman1889-Regular.otf) · [TTF](fonts/BostonExpandedRoman1889-Regular.ttf) · [WOFF2](web/BostonExpandedRoman1889-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Boston Expanded Roman 1889"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the consulted specimen

**Foundry:** Boston Type Foundry (specimen publisher)

**Observed:** Both complete alphabets, all ten figures, ampersand, dollar, the double oblique hyphen, punctuation and five f ligatures come from the stock table on printed p. 27. Three repeated alphabet columns provide alternate impressions of the same sorts.

**Reconstructed:** No visible character shapes are inferred. Digital advances, bearings and baseline placements are new. The everyday hyphen and ASCII apostrophe share the observed double-hyphen and apostrophe forms. The family name describes the lettering shown in the table.

## Sources

1. [Specimen book from the Boston Type Foundry (1889), wood-type stock table, printed p. 27, archive leaf 33](https://archive.org/details/specimenbookfrom00unse/page/n33/mode/1up) — 1889 United States publication, public domain by age. The Library of Congress contributed the scan and reports no known copyright restrictions. Original JP2 archive member retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build boston-expanded-roman-1889
python scripts/fontrevival.py check boston-expanded-roman-1889
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph boston-expanded-roman-1889 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
