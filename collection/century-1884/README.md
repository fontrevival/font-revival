# Century 1884

An ornamental display roman with curled capitals, descending terminals and oldstyle figures.

![Century 1884 specimen](specimens/preview.png)

**1884 · Regular · Version 1.000 · 67 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Century1884-Regular.otf) · [TTF](fonts/Century1884-Regular.ttf) · [WOFF2](web/Century1884-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Century 1884"`. Designed for display sizes.

## Design

**Designer:** John K. Rogers

**Foundry:** Boston Type Foundry

**Observed:** Complete historical uppercase and lowercase alphabets and all ten figures from United States design patent D15,082 and matched specimen impressions.

**Reconstructed:** The historical sorts are drawn directly from their retained impressions. A digital word space is included. The straight apostrophe also addresses the observed apostrophe drawing.

## Sources

1. [John K. Rogers, US design patent D15,082, original type impression plate (June 17, 1884)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D015082) — United States federal patent publication, 1884. Public domain. Original PDF and extracted impression image retained. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D015082).
2. [Central/Boston Series specimen (1892), Century, archive leaf 138](https://archive.org/details/CentralBoston1892Specimen/page/n138/mode/1up) — 1892 United States publication in the public domain. University of Michigan copy and Internet Archive digitization. [Rights basis](https://archive.org/details/CentralBoston1892Specimen/page/n138/mode/1up).
3. [Boston Type Foundry specimen (1889), Century, printed p. 202, archive leaf 208](https://archive.org/details/specimenbookfrom00unse/page/n208/mode/1up) — 1889 United States publication in the public domain. Library of Congress copy and Internet Archive digitization. [Rights basis](https://archive.org/details/specimenbookfrom00unse/page/n208/mode/1up).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build century-1884
python scripts/fontrevival.py check century-1884
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph century-1884 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
