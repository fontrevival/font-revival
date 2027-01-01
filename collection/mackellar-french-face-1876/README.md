# MacKellar French Face 1876

A Roman with fine cross strokes, a hook under the bowl of Q and a curled stroke inside the lower loop of g. The Fourth Uniform Series supplies both the full and small capitals.

![MacKellar French Face 1876 specimen](specimens/preview.png)

**1876 · Regular · Version 1.000 · 74 characters · MIT or SIL OFL 1.1**

[OTF](fonts/MacKellarFrenchFace1876-Regular.otf) · [TTF](fonts/MacKellarFrenchFace1876-Regular.ttf) · [WOFF2](web/MacKellarFrenchFace1876-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "MacKellar French Face 1876"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the specimens

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** The 1876 Handy Book calls this French Face. Its John Bull passage gives x in dexterous. The accompanying verses supply punctuation. The 1878 Pica shows small capitals, æ in vigiliæ and ë in fringëd. The 1892 Compact Book preserves both the Pica alphabet and a clearer Small Pica W.

**Reconstructed:** All drawings follow the printed examples. Scale, alignment, spacing and kerning are editorial. The straight apostrophe shares the printed curved apostrophe.

## Sources

1. [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n81, printed page 55](https://archive.org/details/printershandyboo00mack/page/n81/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
2. [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n129, printed page 105](https://archive.org/details/eleventhbookofsp00mack/page/n129/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
3. [Compact Book of Specimens, twentieth issue, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n129, printed page 145](https://archive.org/details/specimensofprint00mackrich/page/n129/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
4. [Compact Book of Specimens, twentieth issue, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n133, printed page 149](https://archive.org/details/specimensofprint00mackrich/page/n133/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build mackellar-french-face-1876
python scripts/fontrevival.py check mackellar-french-face-1876
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph mackellar-french-face-1876 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
