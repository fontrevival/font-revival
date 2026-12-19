# Palmer and Rey Old Style Antique 1887

A broad slab serif with a long foot on the L, a descending J and old-style figures.

![Palmer and Rey Old Style Antique 1887 specimen](specimens/preview.png)

**1887 · Regular · Version 1.000 · 67 characters · MIT or SIL OFL 1.1**

[OTF](fonts/PalmerReyOldStyleAntique1887-Regular.otf) · [TTF](fonts/PalmerReyOldStyleAntique1887-Regular.ttf) · [WOFF2](web/PalmerReyOldStyleAntique1887-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Palmer and Rey Old Style Antique 1887"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the specimen

**Foundry:** Palmer & Rey

**Observed:** Palmer & Rey printed Old Style Antique in seven sizes. The Great Primer setting reads “EVERY MAN WILL BE THY Friend if thou hast wherewith to spend 8”. The Government Printing Office shows four complete alphabets under the same name.

**Reconstructed:** The 1897 sheet supplies the capitals J, Q, X and Z and the lowercase j, q, x and z missing from this page. Its clear impressions of C, G, K, P, b, g, y and the figures 0 through 3 complete the selection. The other printed characters come from Palmer & Rey. The two pages agree on the shape of the L, the curled foot of t and the heights of the low figures. Vertical alignment, spacing and pair adjustments are editorial.

## Sources

1. [Palmer & Rey, Third Revised Specimen Book, 1887. Old Style Antique, printed page 118, archive leaf n128.](https://archive.org/details/thirdrevisedspec00palmrich/page/n128/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
2. [United States Government Printing Office, Specimens of the Job Division Type, 1897. Old Style Antique, printed page 69, archive leaf n145.](https://archive.org/details/specimensofjobdi00unit/page/n145/mode/1up) — The United States Government Printing Office published this specimen in Washington in 1897. The original publication is in the public domain in the United States. [Rights basis](https://archive.org/metadata/specimensofjobdi00unit).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build palmer-rey-old-style-antique-1887
python scripts/fontrevival.py check palmer-rey-old-style-antique-1887
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph palmer-rey-old-style-antique-1887 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
