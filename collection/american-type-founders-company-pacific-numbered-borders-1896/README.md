# American Type Founders Company Pacific Numbered Borders 1896

Independent numbered border components from the Pacific Coast Blue Book.

![Historical scan beside the vector revival](specimens/preview.png)

**20 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/AmericanTypeFoundersCompanyPacificNumberedBorders1896-Regular.otf) · [TTF](fonts/AmericanTypeFoundersCompanyPacificNumberedBorders1896-Regular.ttf) · [WOFF2](web/AmericanTypeFoundersCompanyPacificNumberedBorders1896-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/american-type-founders-company-pacific-numbered-borders-1896-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/american-type-founders-company-pacific-numbered-borders-1896/svg/american-type-founders-company-pacific-1896-p568-numbered-border-23-repeat.svg"
     alt="Interlocking square cross with a central diamond" height="96">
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
    width: 0.816406em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Interlocking square cross with a central diamond">
  <use href="collection/american-type-founders-company-pacific-numbered-borders-1896/web/icons.svg#american-type-founders-company-pacific-1896-p568-numbered-border-23-repeat"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/american-type-founders-company-pacific-numbered-borders-1896/web/icons.css">
<span class="fr-icon fr-american-type-founders-company-pacific-1896-p568-numbered-border-23-repeat" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Interlocking square cross with a central diamond</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E001 and is recommended from
94 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** American Type Founders Company, San Francisco

**Designer:** Original engravers uncredited

**Observed:** The specimen shows reusable single casting impressions within the border settings.

**Interpreted or new:** The measured period and native ink align consecutive pieces. Point body records the foundry offering.

- [Pacific Coast Blue Book, 1896, p. 568. Numbered Border.](https://archive.org/details/pacificcoastblue00amerrich/page/n572/mode/1up) — Original United States printing published in 1896, public domain. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).
- [Pacific Coast Blue Book, 1896, p. 569. Numbered Border.](https://archive.org/details/pacificcoastblue00amerrich/page/n573/mode/1up) — Original United States printing published in 1896, public domain. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).
- [Pacific Coast Blue Book, 1896, p. 572. Numbered Border.](https://archive.org/details/pacificcoastblue00amerrich/page/n576/mode/1up) — Original United States printing published in 1896, public domain. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).
- [Pacific Coast Blue Book, 1896, p. 577. Numbered Border.](https://archive.org/details/pacificcoastblue00amerrich/page/n581/mode/1up) — Original United States printing published in 1896, public domain. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).
- [Pacific Coast Blue Book, 1896, p. 578. Numbered Border.](https://archive.org/details/pacificcoastblue00amerrich/page/n582/mode/1up) — Original United States printing published in 1896, public domain. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).
- [Pacific Coast Blue Book, 1896, p. 583. Numbered Border.](https://archive.org/details/pacificcoastblue00amerrich/page/n587/mode/1up) — Original United States printing published in 1896, public domain. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build american-type-founders-company-pacific-numbered-borders-1896
python scripts/fontrevival.py sizecheck american-type-founders-company-pacific-numbered-borders-1896
python scripts/fontrevival.py check american-type-founders-company-pacific-numbered-borders-1896
python scripts/fontrevival.py glyph american-type-founders-company-pacific-numbered-borders-1896 uniE001
```
