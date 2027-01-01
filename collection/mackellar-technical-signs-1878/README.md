# MacKellar Technical Signs 1878

Individually printed algebraic and technical signs, including indexed radicals, compound relations and prime marks.

![Historical scan beside the vector revival](specimens/preview.png)

**23 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarTechnicalSigns1878-Regular.otf) · [TTF](fonts/MacKellarTechnicalSigns1878-Regular.ttf) · [WOFF2](web/MacKellarTechnicalSigns1878-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-technical-signs-1878-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/mackellar-technical-signs-1878/svg/mackellar-1878-p717-nonpareil-17.svg"
     alt="Slanted outline parallelogram" height="96">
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
    width: 0.769531em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Slanted outline parallelogram">
  <use href="collection/mackellar-technical-signs-1878/web/icons.svg#mackellar-1878-p717-nonpareil-17"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/mackellar-technical-signs-1878/web/icons.css">
<span class="fr-icon fr-mackellar-1878-p717-nonpareil-17" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Slanted outline parallelogram</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E001 and is recommended from
30 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Designer:** Original engravers uncredited

**Observed:** The two original copies print these signs together on p. 717. The expanded charts provide engraved forms omitted from the revised 1892 algebraic selection.

**Interpreted or new:** The clearest native outlines preserve the engraved detail. The inventory cross-references related dimensions, reflections and prior stock. The outlines in glyphs/ follow the two impressions on page 717, including the upright index on the first radical. See signs.json for comparisons with the three Chicago settings and for the positions of all the signs.

- [MacKellar, Smiths & Jordan, 1878, p. 717, Algebraic and Medical Signs.](https://archive.org/details/eleventhbookofsp00mack/page/n619/mode/1up) — Original United States printing published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, 1885, p. 717, Algebraic and Medical Signs.](https://archive.org/details/cu31924032183760/page/n797/mode/1up) — Original United States printing published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 486, printed page 476.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=486) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-technical-signs-1878
python scripts/fontrevival.py sizecheck mackellar-technical-signs-1878
python scripts/fontrevival.py check mackellar-technical-signs-1878
python scripts/fontrevival.py glyph mackellar-technical-signs-1878 uniE001
```
