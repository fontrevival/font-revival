# MacKellar Grotesque Card Borders 1885

Seven complete geometric card frames and the heavy oval from the Philadelphia foundry’s specimen of mitered brass rules.

![Historical scan beside the vector revival](specimens/preview.png)

**8 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarGrotesqueCardBorders1885-Regular.otf) · [TTF](fonts/MacKellarGrotesqueCardBorders1885-Regular.ttf) · [WOFF2](web/MacKellarGrotesqueCardBorders1885-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-grotesque-card-borders-1885-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/mackellar-grotesque-card-borders-1885/svg/mackellar-1885-grotesque-card-101.svg"
     alt="Grotesque Card Border 101, crossed hexagon with paired side junctions" height="96">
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
    width: 0.573000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Grotesque Card Border 101, crossed hexagon with paired side junctions">
  <use href="collection/mackellar-grotesque-card-borders-1885/web/icons.svg#mackellar-1885-grotesque-card-101"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/mackellar-grotesque-card-borders-1885/web/icons.css">
<span class="fr-icon fr-mackellar-1885-grotesque-card-101" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Grotesque Card Border 101, crossed hexagon with paired side junctions</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
80 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan

**Designer:** Historical designer uncredited

**Observed:** The plate numbers the frames, which have crossed, stepped or curved joints, and prints the weighted oval in nine sizes and orientations. The 1878 and 1885 impressions agree.

**Interpreted or new:** The card outlines follow each printed setting. Separate samples and price labels inside the frames are excluded. No. 7 provides the single scalable heavy oval.

- [Eleventh Book of Specimens, 1885, printed p. 39, Grotesque Card Borders and Heavy Ovals](https://archive.org/details/cu31924032183760/page/n45/mode/1up) — United States type specimen published in 1885, public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, 1878, printed p. 39, Grotesque Card Borders and Heavy Ovals](https://archive.org/details/eleventhbookofsp00mack/page/n39/mode/1up) — United States type specimen published in 1878, public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-grotesque-card-borders-1885
python scripts/fontrevival.py sizecheck mackellar-grotesque-card-borders-1885
python scripts/fontrevival.py check mackellar-grotesque-card-borders-1885
python scripts/fontrevival.py glyph mackellar-grotesque-card-borders-1885 uniE000
```
