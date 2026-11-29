# Art Gothic 1886

A late nineteenth-century display face with sharply canted strokes, spiral forms, and sweeping descenders.

![Art Gothic 1886 specimen](specimens/preview.png)

**1886 · Regular · Version 1.000 · 75 characters · MIT or SIL OFL 1.1**

[OTF](fonts/ArtGothic1886-Regular.otf) · [TTF](fonts/ArtGothic1886-Regular.ttf) · [WOFF2](web/ArtGothic1886-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Art Gothic 1886"`. Designed for display sizes.

## Design

**Designer:** Gustave F. Schroeder, after lettering identified by James A. St. John

**Foundry:** Central Type Foundry

**Observed:** The 1886 Central printing, Boston p. 188, Palmer and Rey p. 224, later American Type Founders impressions, and the 1887 patent document the complete letters, figures, punctuation, currency, and alternate forms used here.

**Reconstructed:** The revival reconciles the measured heights of the different metal bodies and introduces digital spacing. The patent-only sorts have fitted Bézier curves around observed strokes and terminals where the scan damaged their edges.

## Sources

1. [Central Type Foundry, Art Gothic, The Inland Printer (April 1886), vol. 3 no. 7, p. 410](https://circuitousroot.com/images/artifice/letters/press/typemaking/history/typeface-index/a/art-gothic-central/inland-printer-v03n07-1886-04-uw-0600grey-410-type-specimens-central-type-foundry-crop-4392x5868.png) — 1886 United States publication in the public domain. University of Wisconsin 600 dpi grayscale scan documented by CircuitousRoot. [Rights basis](https://circuitousroot.com/artifice/letters/press/typemaking/history/typeface-index/a/art-gothic-central/index.html).
2. [Carl Schraubstadter, U.S. design patent D17,350 (1887), printing type](https://circuitousroot.com/images/artifice/letters/press/typemaking/history/typeface-index/a/art-gothic-central/us-d017350-1887-05-17-st-john-schroeder-art-gothic.pdf) — United States patent illustration published in 1887. Public domain in the United States. [Rights basis](https://patents.google.com/patent/USD17350S/en).
3. [Boston Type Foundry, Specimen Book (1889), printed p. 188](https://archive.org/details/specimenbookfrom00unse/page/n194/mode/1up) — 1889 United States publication in the public domain. Library of Congress copy, Internet Archive digitization. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
4. [Palmer and Rey, Fifth Revised Specimen Book (1892), Art Gothic, printed p. 224](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/palmer-rey/palmer-rey-1892-google-stanford--Specimen_Book_and_Price_List_of_Printing--also-illus-equipment-ads.pdf#page=233) — 1892 United States publication in the public domain. Google Books scan of the Stanford University copy. Exact 889-by-1478 JPEG 2000 page image extracted from the full PDF. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/palmer-rey/index.html).
5. [American Type Founders, Pacific Coast Blue Book (1896), printed p. 379](https://archive.org/details/pacificcoastblue00amerrich/page/n383/mode/1up) — 1896 United States publication in the public domain. University of California Libraries copy, Internet Archive digitization. [Rights basis](https://archive.org/metadata/pacificcoastblue00amerrich).
6. [American Type Founders, The Desk Book of Printing Types (1898), printed p. 431](https://archive.org/details/deskbookofprinti00amer/page/n433/mode/1up) — 1898 United States publication in the public domain. Internet Archive digitization. [Rights basis](https://archive.org/metadata/deskbookofprinti00amer).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build art-gothic-1886
python scripts/fontrevival.py check art-gothic-1886
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph art-gothic-1886 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
