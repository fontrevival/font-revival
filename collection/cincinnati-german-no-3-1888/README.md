# Cincinnati German No. 3 1888

A Fraktur book face with a double curve in W, a loop below x and separate long and round forms of s.

![Cincinnati German No. 3 1888 specimen](specimens/preview.png)

**1888 · Regular · Version 1.000 · 72 characters · MIT or SIL OFL 1.1**

[OTF](fonts/CincinnatiGermanNo31888-Regular.otf) · [TTF](fonts/CincinnatiGermanNo31888-Regular.ttf) · [WOFF2](web/CincinnatiGermanNo31888-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Cincinnati German No. 3 1888"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the specimens

**Foundry:** Cincinnati Type Foundry

**Observed:** The Cincinnati Type Foundry printed Long Primer German No. 3 on page 93. The chart has an I between P and R. The corresponding German No. 411 in the American Type Founders Company specimen of 1896 supplies Q. Its chart has long s and omits j. Both j and round s appear in Cincinnati.

**Reconstructed:** One scalable rendering of the two matching settings. The historical I serves for J as in the printed prose. The hyphen key enters the printed double hyphen. The separation of two touching dots on ö, alignment, spacing and kerning are editorial.

## Sources

1. [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 131, printed page 93.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=131) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
2. [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 131, Google PDF page 132, image 958, printed page 93.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=131) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
3. [American Type Founders Company Collective Specimen Book 1896, German Plain Faces, 10 Point German No. 411, printed p. 565](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-23-blackletter-text-german-publicdomain.pdf#page=24) — Historical United States specimen in the public domain by age. Original source image retained. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build cincinnati-german-no-3-1888
python scripts/fontrevival.py check cincinnati-german-no-3-1888
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph cincinnati-german-no-3-1888 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
