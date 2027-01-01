# American Type Founders Company Cuts 1898

A copper alloy trade mark from the running heads of A Desk Book of Printing Types.

![Historical scan beside the vector revival](specimens/preview.png)

**1 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/AmericanTypeFoundersCompanyCuts1898-Regular.otf) · [TTF](fonts/AmericanTypeFoundersCompanyCuts1898-Regular.ttf) · [WOFF2](web/AmericanTypeFoundersCompanyCuts1898-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/american-type-founders-company-cuts-1898-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/american-type-founders-company-cuts-1898/svg/american-type-founders-company-1898-copper-alloy-coins.svg"
     alt="Two coins with a portrait and a copper alloy inscription" height="96">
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
    width: 1.420410em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Two coins with a portrait and a copper alloy inscription">
  <use href="collection/american-type-founders-company-cuts-1898/web/icons.svg#american-type-founders-company-1898-copper-alloy-coins"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/american-type-founders-company-cuts-1898/web/icons.css">
<span class="fr-icon fr-american-type-founders-company-1898-copper-alloy-coins" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Two coins with a portrait and a copper alloy inscription</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
224 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** American Type Founders Company

**Designer:** Original designer uncredited

**Observed:** A head in profile faces left with eight stars and the date 1876. The coin in front reads COPPER ALLOY. The surrounding inscription names the American Type Founders Company.

**Interpreted or new:** I levelled the centres and made the two rims round. The front coin is a little larger. I opened the small gaps between the letters and followed the surviving strokes in the wreath, hair and headband. The marks on the band are too small to read with confidence.

- [American Type Founders Company, A Desk Book of Printing Types, 1898, archive n582, printed page 592](https://archive.org/details/deskbookofprinti00amer/page/n582/mode/1up) — United States publication of 1898. Public domain by age. [Rights basis](https://archive.org/details/deskbookofprinti00amer).
- [American Type Founders Company, A Desk Book of Printing Types, 1898, archive n269, printed page 251](https://archive.org/details/deskbookofprinti00amer/page/n269/mode/1up) — United States publication of 1898. Public domain by age. [Rights basis](https://archive.org/details/deskbookofprinti00amer).
- [American Type Founders Company, A Desk Book of Printing Types, 1898, archive n166, printed page 140](https://archive.org/details/deskbookofprinti00amer/page/n166/mode/1up) — United States publication of 1898. Public domain by age. [Rights basis](https://archive.org/details/deskbookofprinti00amer).
- [American Type Founders Company, A Desk Book of Printing Types, 1898, archive n39, printed page 13](https://archive.org/details/deskbookofprinti00amer/page/n39/mode/1up) — United States publication of 1898. Public domain by age. [Rights basis](https://archive.org/details/deskbookofprinti00amer).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build american-type-founders-company-cuts-1898
python scripts/fontrevival.py sizecheck american-type-founders-company-cuts-1898
python scripts/fontrevival.py check american-type-founders-company-cuts-1898
python scripts/fontrevival.py glyph american-type-founders-company-cuts-1898 uniE000
```
