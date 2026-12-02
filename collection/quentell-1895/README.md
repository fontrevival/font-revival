# Quentell 1895

A high-contrast upright display face with side-weighted rounds, almost serifless terminals and short forks.

![Quentell 1895 specimen](specimens/preview.png)

**1895 · Regular · Version 1.000 · 74 characters · MIT or SIL OFL 1.1**

[OTF](fonts/Quentell1895-Regular.otf) · [TTF](fonts/Quentell1895-Regular.ttf) · [WOFF2](web/Quentell1895-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Quentell 1895"`. Designed for display sizes.

## Design

**Designer:** William P. Quentell

**Foundry:** American Type Founders, Central Type Foundry branch

**Observed:** Complete uppercase and lowercase alphabets, full figures, nine original fractions and a printed apostrophe from exact Quentell trade impressions and design patent D24,683.

**Reconstructed:** A digital word space, proportional letter spacing and tabular figures. Straight apostrophe addresses the native raised mark.

## Sources

1. [William P. Quentell, US design patent D24,683, September 17, 1895](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D024683) — Nineteenth-century US design patent. Public domain by age and as a federal patent record. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D024683).
2. [D24,683, original native letter witness](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D024683) — Nineteenth-century US design patent. Public domain by age and as a federal patent record. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D024683).
3. [D24,683, registered impression plate](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D024683) — Nineteenth-century US design patent. Public domain by age and as a federal patent record. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D024683).
4. [ATF Pacific Coast Blue Book (1896), Quentell, p. 469, archive leaf 473](https://archive.org/details/pacificcoastblue00amerrich/page/n473/mode/1up) — Nineteenth-century United States publication in the public domain. Original Internet Archive scan retained. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich/page/n473/mode/1up).
5. [ATF Pacific Coast Blue Book (1896), Quentell, p. 470, archive leaf 474](https://archive.org/details/pacificcoastblue00amerrich/page/n474/mode/1up) — Nineteenth-century United States publication in the public domain. Original Internet Archive scan retained. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich/page/n474/mode/1up).
6. [ATF Pacific Coast Blue Book (1896), Quentell, p. 471, archive leaf 475](https://archive.org/details/pacificcoastblue00amerrich/page/n475/mode/1up) — Nineteenth-century United States publication in the public domain. Original Internet Archive scan retained. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich/page/n475/mode/1up).
7. [ATF Specimens of Modern Printing Types (1897), Quentell, p. 306, archive leaf 374](https://archive.org/details/specimensofprint00amerrich/page/n374/mode/1up) — Nineteenth-century United States publication in the public domain. Original Internet Archive scan retained. [Rights basis](https://archive.org/details/specimensofprint00amerrich/page/n374/mode/1up).
8. [ATF Specimens of Modern Printing Types (1897), Quentell, p. 307, archive leaf 375](https://archive.org/details/specimensofprint00amerrich/page/n375/mode/1up) — Nineteenth-century United States publication in the public domain. Original Internet Archive scan retained. [Rights basis](https://archive.org/details/specimensofprint00amerrich/page/n375/mode/1up).
9. [ATF Desk Book (1898), Quentell Fractions, p. 568, leaf 587](https://archive.org/details/ATF1898DeskBook/page/n587/mode/1up) — Nineteenth-century US publication in the public domain. New York Public Library copy. [Rights basis](https://archive.org/details/ATF1898DeskBook/page/n587/mode/1up).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build quentell-1895
python scripts/fontrevival.py check quentell-1895
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph quentell-1895 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
