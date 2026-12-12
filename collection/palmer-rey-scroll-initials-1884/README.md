# Palmer and Rey Scroll Initials 1884

A serif capital at the centre of a tall pen flourish. The 1884 San Francisco specimen shows these initials in four overlapping series.

![Palmer and Rey Scroll Initials 1884 specimen](specimens/preview.png)

**1884 · Regular · Version 1.000 · 27 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/PalmerReyScrollInitials1884-Regular.otf) · [TTF](fonts/PalmerReyScrollInitials1884-Regular.ttf) · [WOFF2](web/PalmerReyScrollInitials1884-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Palmer and Rey Scroll Initials 1884"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the specimen

**Foundry:** Palmer & Rey

**Observed:** The line of Series 40 runs from A to P. Series 41 continues from Q to Z and repeats A, B and C. The larger Series 42 and 43 show D to N and O to V. The flourishes follow the same paths at the repeated letters, including the loop to the left of O and the diamond below U.

**Reconstructed:** The central serif letters share a digital baseline. Three scales relate the selected sizes, leaving the surrounding scrolls, fine stems and irregular widths intact. Spacing and line metrics are editorial.

## Sources

1. [Palmer & Rey, New Specimen Book, 1884, archive leaf n85](https://archive.org/details/newspecimenbook00palmrich/page/n85/mode/1up) — Printed in San Francisco in 1884. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/newspecimenbook00palmrich).
2. [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n231](https://archive.org/details/thirdrevisedspec00palmrich/page/n231/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build palmer-rey-scroll-initials-1884
python scripts/fontrevival.py check palmer-rey-scroll-initials-1884
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph palmer-rey-scroll-initials-1884 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
