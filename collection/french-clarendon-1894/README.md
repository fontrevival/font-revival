# French Clarendon 1894

Reversed-contrast slab serif with thin uprights, heavy horizontal serifs and compact lining figures.

![French Clarendon 1894 specimen](specimens/preview.png)

**1894 · Regular · Version 1.002 · 70 characters · MIT or SIL OFL 1.1**

[OTF](fonts/FrenchClarendon1894-Regular.otf) · [TTF](fonts/FrenchClarendon1894-Regular.ttf) · [WOFF2](web/FrenchClarendon1894-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "French Clarendon 1894"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the consulted specimens

**Foundry:** John Ryan Foundry and Marder, Luse & Co., specimen sellers. Also shown by American Type Founders, branch B4.

**Observed:** Both full Latin cases and all ten figures come from the named original French Clarendon. Ryan’s 1894 pages establish the family. The 1896 specimen of the American Type Founders Company supplies the original lowercase q in Picturesque, and the GPO 1904 source supplies j and x. The 1889 Marder, Luse & Co. original supplies a witnessed exclamation mark, question mark and hyphen. The Chicago guide for 1890 supplies F, M, 3, 4, 5 and 8.

**Reconstructed:** Repair two small breaks in k and y and separate the serifs of x. Baseline placement and spacing are editorial.

## Sources

1. [John Ryan Foundry, Latest and Standard Faces in Type (1894), French Clarendon, printed p. 195, archive leaf 201](https://archive.org/details/lateststandardfa00ryan/page/n201/mode/1up) — Original United States publication in the public domain by age; native scan retained. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
2. [John Ryan Foundry, Latest and Standard Faces in Type (1894), French Clarendon, printed p. 196, archive leaf 202](https://archive.org/details/lateststandardfa00ryan/page/n202/mode/1up) — Original United States publication in the public domain by age; native scan retained. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
3. [American Type Founders Collective Specimen (1896), French Clarendon No. 40, printed p. 190, part 12 PDF leaf 4](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-12-publicdomain.pdf) — Original United States publication in the public domain by age; native scan retained. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/).
4. [Government Printing Office Specimens of Job Room Type (1904), French Clarendon, printed p. 128, archive leaf 144](https://archive.org/details/123459_1904/page/n144/mode/1up) — Original United States publication in the public domain by age; native scan retained. [Rights basis](https://archive.org/metadata/123459_1904).
5. [Marder, Luse & Co. (1889), French Clarendon, printed p. 34](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080&seq=40) — Historical Chicago specimen published March 1889. Public domain by age. New York Public Library copy. [Rights basis](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080).
6. [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 283, printed page 275.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=283) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build french-clarendon-1894
python scripts/fontrevival.py check french-clarendon-1894
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph french-clarendon-1894 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
