# Marder Body Logotypes 1889

All seventy-five numbered two-letter, three-letter, word and punctuation sorts from Marder’s 1889 body-letter logotype case.

![Historical scan beside the vector revival](specimens/preview.png)

**75 icon(s) · Version 1.002 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MarderBodyLogotypes1889-Regular.otf) · [TTF](fonts/MarderBodyLogotypes1889-Regular.ttf) · [WOFF2](web/MarderBodyLogotypes1889-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/marder-body-logotypes-1889-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/marder-body-logotypes-1889/svg/marder-luse-1889-p16-logotype-01.svg"
     alt="Low double quotation mark logotype" height="96">
```

### Monochrome sprite

Serve the HTML and the sprite from the same website. Set the CSS `color`
property to change the ink. For a local file, use the individual SVG above.

```html
<style>
  .revival-cut {
    display: inline-block;
    font-size: 96px;
    height: 1em;
    width: 0.415000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Low double quotation mark logotype">
  <use href="collection/marder-body-logotypes-1889/web/icons.svg#marder-luse-1889-p16-logotype-01"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/marder-body-logotypes-1889/web/icons.css">
<span class="fr-icon fr-marder-luse-1889-p16-logotype-01" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Low double quotation mark logotype</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
32 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Marder, Luse & Co., Chicago

**Designer:** Marder, Luse & Co.

**Observed:** The numbered case in the 1889 catalogue lists all seventy-five sorts. The 1890 guide prints the full list twice, in Brevier No. 17 and Bourgeois No. 15.

**Interpreted or new:** The 1889 case determines the spacing and position of each sort. The Brevier impressions of 1890 supply the letters. Compensate for ink spread and reopen small spaces in and between the letters. The two turns of s are reconstructed from separate impressions.

- [Marder, Luse & Co., Abridged Specimen Book, 1889, Logotypes for Body Letter Fonts, printed p. 16](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080&seq=22) — Original United States foundry catalogue published in 1889, public domain by age. New York Public Library copy. [Rights basis](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080).
- [Abridged Specimen Book of Printing Type from Marder, Luse & Co., Type Founders, Chicago, Ill., 1889. New York Public Library copy, HathiTrust page 22, Google PDF page 23, image 186, printed page 16.](https://hdl.handle.net/2027/nyp.33433000824080?urlappend=%3Bseq=22) — Original United States printing published in Chicago in 1889. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000824080).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 201, printed page 195.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=201) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 202, printed page 196.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=202) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build marder-body-logotypes-1889
python scripts/fontrevival.py sizecheck marder-body-logotypes-1889
python scripts/fontrevival.py check marder-body-logotypes-1889
python scripts/fontrevival.py glyph marder-body-logotypes-1889 uniE000
```
