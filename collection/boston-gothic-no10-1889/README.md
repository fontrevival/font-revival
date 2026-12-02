# Boston Gothic No. 10 1889

Light geometric capitals with curled swashes and plain alternates, revived from the Boston and American Type Founders specimens.

![Boston Gothic No. 10 1889 specimen](specimens/preview.png)

**1889 · Regular · Version 1.001 · 69 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/BostonGothicNo101889-Regular.otf) · [TTF](fonts/BostonGothicNo101889-Regular.ttf) · [WOFF2](web/BostonGothicNo101889-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Boston Gothic No. 10 1889"`. Designed for display sizes.

## Design

**Designer:** Unidentified in the consulted specimens

**Foundry:** Cincinnati Type Foundry (earliest documented caster), Central Type Foundry and Boston Type Foundry (specimen sellers)

**Observed:** The complete capital alphabet, ten figures, exclamation mark, comma, period, hyphen, apostrophe and thirteen historic plain alternates are traced from original impressions. The ATF witness supplies J, X and Z. Plain alternate capitals are available through stylistic set 1. The original Cincinnati Type Foundry specimen of 1882 supplies the plain F, H and M and also shows the matching swashed letters.

**Reconstructed:** Spacing, kerning, the space width, and cross-size alignment are editorial. Measured strokes were squared and optical-body weight harmonized with the display samples. Source spots and slight page lean were removed. Lowercase and ASCII apostrophe are input aliases. No letter or digit is invented.

## Sources

1. [Boston Type Foundry, Specimen Book (1889), printed p. 162](https://archive.org/details/specimenbookfrom00unse/page/n168/mode/1up) — 1889 United States publication in the public domain. Library of Congress copy, Internet Archive digitization. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
2. [American Type Founders, Pacific Coast Blue Book (1896), printed p. 304](https://archive.org/details/pacificcoastblue00amerrich/page/n308/mode/1up) — 1896 United States publication in the public domain. University of California Libraries copy, Internet Archive digitization. [Rights basis](https://archive.org/metadata/pacificcoastblue00amerrich).
3. [Cincinnati Type Foundry, Fifteenth Book of Specimens (1882), p. 30b, Gothic No. 10](https://archive.org/details/fifteenthbookofs00cincrich/page/n184/mode/1up) — Original United States printing of 1882, public domain by age. Unchanged Bancroft Library JP2 from Internet Archive. [Rights basis](https://archive.org/metadata/fifteenthbookofs00cincrich).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build boston-gothic-no10-1889
python scripts/fontrevival.py check boston-gothic-no10-1889
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph boston-gothic-no10-1889 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
