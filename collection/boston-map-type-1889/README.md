# Boston Map Type 1889

Light, square-set cartographic capitals with simple linework, drawn from the complete map-type alphabet in the Boston specimen of 1889.

![Boston Map Type 1889 specimen](specimens/preview.png)

**1889 · Regular · Version 1.000 · 53 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/BostonMapType1889-Regular.otf) · [TTF](fonts/BostonMapType1889-Regular.ttf) · [WOFF2](web/BostonMapType1889-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Boston Map Type 1889"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the historical specimen

**Foundry:** Boston Type Foundry, Boston

**Observed:** Complete uppercase A–Z, displayed as two rows of thirteen characters under Long Primer Map Type, printed p. 257. The foundry states that the characters are cast on square bodies. The example diagrams and the partial showing of Pearl half bodies are retained for context.

**Reconstructed:** The square digital cell, spacing and line metrics follow measured source placement. Lowercase input aliases the historical capitals. The space has the common width.

## Sources

1. [Boston Type Foundry specimen (1889), Type for Maps and Diagrams; printed p. 257, PDF p. 265, archive leaf 265](https://archive.org/details/specimenbookfrom00unse/page/n265/mode/1up) — 1889 United States publication, public domain by age. Native page from the Library of Congress copy digitized for the Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build boston-map-type-1889
python scripts/fontrevival.py check boston-map-type-1889
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph boston-map-type-1889 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
