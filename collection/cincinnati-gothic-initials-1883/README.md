# Cincinnati Gothic Initials 1883

Gothic capitals with hooked terminals, accompanied by an ornamented alphabet and the foundry’s separately printed second-ink blocks.

![Cincinnati Gothic Initials 1883 specimen](specimens/preview.png)

**1883 · Regular · Version 1.000 · 27 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/CincinnatiGothicInitials1883-Regular.otf) · [TTF](fonts/CincinnatiGothicInitials1883-Regular.ttf) · [WOFF2](web/CincinnatiGothicInitials1883-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Cincinnati Gothic Initials 1883"`. Designed for display sizes.

## Design

**Designer:** George F. Giesecke of Leipzig, Saxony

**Foundry:** Cincinnati Type Foundry

**Observed:** Giesecke’s March 20, 1883 patent prints all 26 ornamented capitals. The Cincinnati specimen of 1888 and the 1896 collective specimen identify corresponding plain, ornamented and two-colour stock. ATF p. 705 supplies both printing blocks for each capital. Its p. 706 prints a complete plain alphabet and larger ornamented examples.

**Reconstructed:** The four historical body sizes share a digital cap line. The matched plain and second-ink letters share their advance and physical scale. Digital bearings, baseline and the relative placement of the two printed passes follow the measured chart.

## Sources

1. [American Type Founders Company, 1896 Philadelphia collective specimen, printed p. 705, historical part 30, PDF page 1](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-30-initials-publicdomain.pdf#page=1) — United States printing or patent publication before 1900, public domain by age. Original page image retained. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
2. [American Type Founders Company, 1896 Philadelphia collective specimen, printed p. 706, historical part 30, PDF page 2](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-30-initials-publicdomain.pdf#page=2) — United States printing or patent publication before 1900, public domain by age. Original page image retained. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
3. [Cincinnati Type Foundry, Seventeenth Book of Specimens (1888), printed p. 106, New York Public Library copy](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=144) — United States printing or patent publication before 1900, public domain by age. Original page image retained. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/cincinnati/index.html).
4. [Cincinnati Type Foundry, Seventeenth Book of Specimens (1888), printed p. 107, New York Public Library copy](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=145) — United States printing or patent publication before 1900, public domain by age. Original page image retained. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/cincinnati/index.html).
5. [George F. Giesecke, U.S. design patent 13,795, Gothic Initials, issued March 20, 1883, drawing sheet](https://patents.google.com/patent/USD13795S/en) — United States printing or patent publication before 1900, public domain by age. Original page image retained. [Rights basis](https://patentimages.storage.googleapis.com/a0/78/96/aed93460f2cb54/USD13795.pdf).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build cincinnati-gothic-initials-1883
python scripts/fontrevival.py check cincinnati-gothic-initials-1883
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph cincinnati-gothic-initials-1883 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
