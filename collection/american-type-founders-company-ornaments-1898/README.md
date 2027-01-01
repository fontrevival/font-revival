# American Type Founders Company Ornaments 1898

A word divider with six short rays around a dot, from the 1898 Desk Book.

![Historical scan beside the vector revival](specimens/preview.png)

**1 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/AmericanTypeFoundersCompanyOrnaments1898-Regular.otf) · [TTF](fonts/AmericanTypeFoundersCompanyOrnaments1898-Regular.ttf) · [WOFF2](web/AmericanTypeFoundersCompanyOrnaments1898-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/american-type-founders-company-ornaments-1898-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/american-type-founders-company-ornaments-1898/svg/american-type-founders-company-1898-p279-six-ray-divider.svg"
     alt="Six short rays around a dot" height="96">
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
    width: 0.843750em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Six short rays around a dot">
  <use href="collection/american-type-founders-company-ornaments-1898/web/icons.svg#american-type-founders-company-1898-p279-six-ray-divider"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/american-type-founders-company-ornaments-1898/web/icons.css">
<span class="fr-icon fr-american-type-founders-company-1898-p279-six-ray-divider" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Six short rays around a dot</span>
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

**Foundry:** American Type Founders Company

**Designer:** Original designer uncredited

**Observed:** The divider appears four times in settings of Gothic Wide No. 2 on page 279. The two largest impressions show a gap between each of the rays and the centre.

**Interpreted or new:** I centred the vertical rays and paired the four diagonal ones across the axis of the dot. The drawing follows the divider between Suburban and Homes.

- [American Type Founders Company, Desk Book, New York Public Library copy, 1898, archive n292, printed page 279](https://archive.org/details/ATF1898DeskBook/page/n292/mode/1up) — United States publication of 1898. Public domain by age. [Rights basis](https://archive.org/details/ATF1898DeskBook).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build american-type-founders-company-ornaments-1898
python scripts/fontrevival.py sizecheck american-type-founders-company-ornaments-1898
python scripts/fontrevival.py check american-type-founders-company-ornaments-1898
python scripts/fontrevival.py glyph american-type-founders-company-ornaments-1898 uniE000
```
