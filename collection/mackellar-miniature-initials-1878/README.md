# MacKellar Miniature Initials 1878

Twelve small blackletter capitals in individual settings of leaves, scrolls and engraved lines.

![Historical scan beside the vector revival](specimens/preview.png)

**12 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarMiniatureInitials1878-Regular.otf) · [TTF](fonts/MacKellarMiniatureInitials1878-Regular.ttf) · [WOFF2](web/MacKellarMiniatureInitials1878-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-miniature-initials-1878-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/mackellar-miniature-initials-1878/svg/mackellar-1878-series-1-initial-a.svg"
     alt="Miniature scroll initial A" height="96">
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
    width: 0.946000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Miniature scroll initial A">
  <use href="collection/mackellar-miniature-initials-1878/web/icons.svg#mackellar-1878-series-1-initial-a"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/mackellar-miniature-initials-1878/web/icons.css">
<span class="fr-icon fr-mackellar-1878-series-1-initial-a" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Miniature scroll initial A</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
91 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan

**Designer:** Historical engravers uncredited

**Observed:** The First Series on page 743 of the Eleventh Book shows A through H, then a J-shaped letter, K, L and M. The 1885 book repeats the same selection.

**Interpreted or new:** Ink from both impressions is guided by hand-drawn curves. Thin strokes, curls, small openings and joins are interpreted from the two printings. Three diagonal hatch lines of the G follow the darker impression. Margins are modern.

- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n825, printed page 743](https://archive.org/details/cu31924032183760/page/n825/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n645, printed page 743](https://archive.org/details/eleventhbookofsp00mack/page/n645/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-miniature-initials-1878
python scripts/fontrevival.py sizecheck mackellar-miniature-initials-1878
python scripts/fontrevival.py check mackellar-miniature-initials-1878
python scripts/fontrevival.py glyph mackellar-miniature-initials-1878 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
