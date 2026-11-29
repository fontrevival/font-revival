# Earle Type-Writer 1889

A fixed-width metal typeface designed to imitate late nineteenth-century typewriting, with fine serifs and historical cancellation sorts.

![Earle Type-Writer 1889 specimen](specimens/preview.png)

**1889 · Regular · Version 1.000 · 87 characters · MIT or SIL OFL 1.1**

[OTF](fonts/EarleTypeWriter1889-Regular.otf) · [TTF](fonts/EarleTypeWriter1889-Regular.ttf) · [WOFF2](web/EarleTypeWriter1889-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Earle Type-Writer 1889"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the Boston specimen

**Foundry:** Central Type Foundry, St. Louis

**Observed:** Complete capitals, lowercase and figures, plus the punctuation, currency signs and fractions shown in the character list and text of the same specimen page. The page also prints separate cancellation sorts for “a”, “the” and “and”. They are retained through optional OpenType substitutions.

**Reconstructed:** No alphabet, figures or punctuation outlines are inferred. Digital line metrics and a common fixed advance register the traced impressions. Minor baseline and sidebearing shifts compensate for uneven printed placement. ASCII quote and apostrophe map to the observed right quotation shapes. Two observed left single quotation marks give the opening double quotation printed in the specimen.

## Sources

1. [Specimen book from the Boston Type Foundry (1889), Earle Style Type-Writer, printed p. 96, archive leaf 102](https://archive.org/details/specimenbookfrom00unse/page/n102/mode/1up) — 1889 United States publication, public domain by age. The Library of Congress contributed the scan and reports no known copyright restrictions. Original archived JP2 member retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build earle-type-writer-1889
python scripts/fontrevival.py check earle-type-writer-1889
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph earle-type-writer-1889 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
