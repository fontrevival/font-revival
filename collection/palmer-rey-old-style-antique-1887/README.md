# Palmer and Rey Old Style Antique 1887

A broad slab serif with a long foot on the L, a descending J and old-style figures.

![Palmer and Rey Old Style Antique 1887 specimen](specimens/preview.png)

**1887 · Regular · Version 1.002 · 69 characters · MIT or SIL OFL 1.1**

[OTF](fonts/PalmerReyOldStyleAntique1887-Regular.otf) · [TTF](fonts/PalmerReyOldStyleAntique1887-Regular.ttf) · [WOFF2](web/PalmerReyOldStyleAntique1887-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Palmer and Rey Old Style Antique 1887"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the specimen

**Foundry:** Palmer & Rey

**Observed:** Palmer & Rey printed seven sizes on page 118. The 1897 government specimen includes four complete alphabets. MacKellar, Smiths & Jordan show the joined fi in “Confidence” on page 78. The 1898 Desk Book repeats the join in “Scientifically” under Old Style Antique No. 40.

**Reconstructed:** The 1887 letter proportions and old-style figure levels govern the setting. The 1897 government alphabet supplies missing sorts. Marder, Luse & Co. supply M, b, 3 and the hyphen. Large settings in the 1892, 1896 and 1898 books clarify flat feet, bowls, the spur of G and the descending loop of g. Alignment, spacing, kerning and optional ligature substitution are editorial.

## Sources

1. [Palmer & Rey, Third Revised Specimen Book, 1887. Old Style Antique, printed page 118, archive leaf n128.](https://archive.org/details/thirdrevisedspec00palmrich/page/n128/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
2. [United States Government Printing Office, Specimens of the Job Division Type, 1897. Old Style Antique, printed page 69, archive leaf n145.](https://archive.org/details/specimensofjobdi00unit/page/n145/mode/1up) — The United States Government Printing Office published this specimen in Washington in 1897. The original publication is in the public domain in the United States. [Rights basis](https://archive.org/metadata/specimensofjobdi00unit).
3. [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 218, printed page 212.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=218) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
4. [Compact Book of Specimens, twentieth issue, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n75, printed page 79](https://archive.org/details/specimensofprint00mackrich/page/n75/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
5. [American Type Founders Company, Specimens of Type, 1896, part 8, printed page 112, PDF page 33](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-08-publicdomain.pdf#page=33) — United States public domain printing of 1896. The reference reproduces an original specimen page from the Garland facsimile. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-08-publicdomain.pdf).
6. [American Type Founders Company, A Desk Book of Printing Types, 1898, archive n164, printed page 138](https://archive.org/details/deskbookofprinti00amer/page/n164/mode/1up) — United States publication of 1898. Public domain by age. [Rights basis](https://archive.org/details/deskbookofprinti00amer).
7. [Compact Book of Specimens, twentieth issue, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n74, printed page 78](https://archive.org/details/specimensofprint00mackrich/page/n74/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).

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
