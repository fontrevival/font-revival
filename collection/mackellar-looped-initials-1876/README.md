# MacKellar Looped Initials 1876

Roman capitals caught in fine loops and pen flourishes. The twenty larger designs run from A to T. Twelve more have distinct arches, knots or pendants.

![Historical scan beside the vector revival](specimens/preview.png)

**32 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarLoopedInitials1876-Regular.otf) · [TTF](fonts/MacKellarLoopedInitials1876-Regular.ttf) · [WOFF2](web/MacKellarLoopedInitials1876-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-looped-initials-1876-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/mackellar-looped-initials-1876/svg/mackellar-1876-series-32-initial-a.svg"
     alt="Arched roman initial A" height="96">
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
    width: 0.581000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Arched roman initial A">
  <use href="collection/mackellar-looped-initials-1876/web/icons.svg#mackellar-1876-series-32-initial-a"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/mackellar-looped-initials-1876/web/icons.css">
<span class="fr-icon fr-mackellar-1876-series-32-initial-a" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Arched roman initial A</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
100 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan

**Designer:** Historical engravers uncredited

**Observed:** Page 344 of the Handy Book shows three related series. The Eleventh Books extend the Thirty-Fourth through T and show additional settings in the Thirty-Second Series. The headings on pages 145 and 271 of the Handy Book show the arched capitals C, H, N and R. Compare H and N with the Thirty-Second Series on page 746 of both Eleventh Books.

**Interpreted or new:** The outlines combine registered ink with hand-drawn guides. Thin stems, flourishes, serifs, loops and their crossings are interpreted from the impressions. The margins are modern. The arched H, N and R follow individual impressions corrected for tilt. The pale turns in R are approximate.

- [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n388, printed page 480](https://archive.org/details/specimensofprint00mackrich/page/n388/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1885, archive n831, printed page 746](https://archive.org/details/cu31924032183760/page/n831/mode/1up) — United States publication of 1885. Public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n521, printed page 344](https://archive.org/details/printershandyboo00mack/page/n521/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
- [Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n651, printed page 746](https://archive.org/details/eleventhbookofsp00mack/page/n651/mode/1up) — United States publication of 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n211, printed page 145](https://archive.org/details/printershandyboo00mack/page/n211/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).
- [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n407, printed page 271](https://archive.org/details/printershandyboo00mack/page/n407/mode/1up) — United States publication of 1876. Public domain by age. [Rights basis](https://archive.org/details/printershandyboo00mack).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-looped-initials-1876
python scripts/fontrevival.py sizecheck mackellar-looped-initials-1876
python scripts/fontrevival.py check mackellar-looped-initials-1876
python scripts/fontrevival.py glyph mackellar-looped-initials-1876 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
