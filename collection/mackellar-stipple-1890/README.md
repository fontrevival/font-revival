# Stipple 1890

Heavy Gothic display capitals and figures in fine stippling with jagged upper and lower edges.

![Stipple 1890 specimen](specimens/preview.png)

**1890 · Regular · Version 1.000 · 63 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/Stipple1890-Regular.otf) · [TTF](fonts/Stipple1890-Regular.ttf) · [WOFF2](web/Stipple1890-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Stipple 1890"`. Designed for display sizes.

## Design

**Designer:** Herman Ihlenburg

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Observed:** The complete capital alphabet and ten figures are directly visible on the original patent plate. The matching historical face is shown in the 1892 specimen on page 339 and the 1896 Collective on page 488.

**Reconstructed:** Directly measured native cell boundaries, common baseline registration and a digital word space. Lowercase input uses the observed capitals.

## Sources

1. [US Design Patent D19660, issued February 18, 1890 to Herman Ihlenburg, native drawing plate image](https://patentimages.storage.googleapis.com/7f/f0/da/2dc03fb919908b/USD19660.pdf) — United States design patent issued in the nineteenth century. Public domain by age and as a federal patent record. [Rights basis](https://patentimages.storage.googleapis.com/7f/f0/da/2dc03fb919908b/USD19660.pdf).
2. [US Design Patent D19660, issued February 18, 1890 to Herman Ihlenburg, full patent](https://patentimages.storage.googleapis.com/7f/f0/da/2dc03fb919908b/USD19660.pdf) — United States design patent issued in the nineteenth century. Public domain by age and as a federal patent record. [Rights basis](https://patentimages.storage.googleapis.com/7f/f0/da/2dc03fb919908b/USD19660.pdf).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build mackellar-stipple-1890
python scripts/fontrevival.py check mackellar-stipple-1890
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph mackellar-stipple-1890 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
