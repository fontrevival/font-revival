# American Type Founders Company German Plain No. 412

The historical German Plain Face No. 412 with open swashed capitals and directly witnessed Fraktur text.

![American Type Founders Company German Plain No. 412 specimen](specimens/preview.png)

**1896 · Regular · Version 1.000 · 75 characters · MIT or SIL OFL 1.1**

[OTF](fonts/AmericanTypeFoundersCompanyGermanPlainNo412-Regular.otf) · [TTF](fonts/AmericanTypeFoundersCompanyGermanPlainNo412-Regular.ttf) · [WOFF2](web/AmericanTypeFoundersCompanyGermanPlainNo412-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "American Type Founders Company German Plain No. 412"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the consulted specimens

**Foundry:** American Type Founders Company, Branch 4

**Observed:** The 12-point Collective specimen supplies the historical capital, lowercase and numeral charts and original prose. Handy prints the same numbered face with lowercase j and corroborates capital I.

**Reconstructed:** Digitally spaced at one scalable size. The historical I and J share one outline. The conventional hyphen key enters the directly witnessed double hyphen.

## Sources

1. [American Type Founders Company Collective Specimen Book 1896, German Plain Faces No. 412, printed p. 563](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-23-blackletter-text-german-publicdomain.pdf#page=22) — Historical United States specimen in the public domain by age. Original source image retained. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
2. [American Type Founders Company Handy Book 1897, German Plain Faces No. 412, printed p. 348, archive leaf 367](https://archive.org/details/cu31924014559730/page/n367/mode/1up) — Historical United States specimen in the public domain by age. Original source image retained. [Rights basis](https://archive.org/metadata/cu31924014559730).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build american-type-founders-company-german-no412-1896
python scripts/fontrevival.py check american-type-founders-company-german-no412-1896
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph american-type-founders-company-german-no412-1896 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
