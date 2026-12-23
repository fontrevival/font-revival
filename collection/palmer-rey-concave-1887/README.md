# Palmer and Rey Concave 1887

Wide display capitals with scooped stems, pointed bowls and a loop in the tail of Q.

![Palmer and Rey Concave 1887 specimen](specimens/preview.png)

**1887 · Regular · Version 1.001 · 42 characters · Capitals only · MIT or SIL OFL 1.1**

[OTF](fonts/PalmerReyConcave1887-Regular.otf) · [TTF](fonts/PalmerReyConcave1887-Regular.ttf) · [WOFF2](web/PalmerReyConcave1887-Regular.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "Palmer and Rey Concave 1887"`. Designed for display sizes.

## Design

**Designer:** Uncredited in the specimen

**Foundry:** Palmer & Rey

**Observed:** Palmer & Rey printed Concave in ten sizes. GOLD PINS shows the pointed O and the deeply curved sides of I. A note beneath that line says that figures accompany each size. Other printers show the J in JACKDAW, Q in SQUALLS and Z in MATERIALIZED. The 1890 Chicago guide prints BATTLE-AXES with a heavy hyphen, and CARDINAL’S with a deep apostrophe.

**Reconstructed:** Palmer & Rey supply 16 capitals. Cincinnati supplies F, the figures 1 through 9 and the comma and period. The two books of Marder, Luse & Co. supply B, C, H, J, M, Q, X and Y, the hyphen and the apostrophe. MacKellar, Smiths & Jordan supply Z and zero. The common cap line, overshoots, space, bearings, pair spacing and shared figure width are editorial.

## Sources

1. [Palmer & Rey, Third Revised Specimen Book, 1887. Concave, printed page 67, PDF page 77.](https://archive.org/details/thirdrevisedspec00palmrich/page/n77/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
2. [Cincinnati Type Foundry, Seventeenth Book of Specimens, 1888. Concave, printed page 76, New York Public Library copy.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=114) — Original 1888 United States printing in the public domain. The linked HathiTrust rendition counts this page as 114. The Google PDF of the same copy includes a wrapper and numbers it 115. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
3. [Marder, Luse & Co., 1889. Concave, printed page 40, PDF page 46.](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080&seq=46) — United States specimen printed in 1889, in the public domain. Original embedded page image. [Rights basis](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080).
4. [Marder, Luse & Co., 1890. Concave, printed page 280, PDF page 288.](https://babel.hathitrust.org/cgi/pt?id=mdp.39015033790497&seq=288) — United States specimen printed in 1890, in the public domain. Original embedded page image. [Rights basis](https://babel.hathitrust.org/cgi/pt?id=mdp.39015033790497).
5. [MacKellar, Smiths & Jordan, Eleventh Book of Specimens, 1878. Long Primer Concave, printed page 359.](https://archive.org/details/eleventhbookofsp00mack/page/n367/mode/1up) — The 1878 United States printing is in the public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
6. [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 289, printed page 281.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=289) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
Copyright (c) 2026 Harold Lehmann. The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build palmer-rey-concave-1887
python scripts/fontrevival.py check palmer-rey-concave-1887
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph palmer-rey-concave-1887 j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
