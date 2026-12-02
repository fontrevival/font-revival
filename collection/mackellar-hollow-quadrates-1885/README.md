# MacKellar Hollow Quadrates 1885

Three horizontally ruled hollow quadrates for upright oval, circular and landscape oval composition.

![Historical scan beside the vector revival](specimens/preview.png)

**3 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarHollowQuadrates1885-Regular.otf) · [TTF](fonts/MacKellarHollowQuadrates1885-Regular.ttf) · [WOFF2](web/MacKellarHollowQuadrates1885-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-hollow-quadrates-1885-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/mackellar-hollow-quadrates-1885/svg/mackellar-1885-p10-hollow-quadrate-upright.svg"
     alt="Upright hollow quadrate with an oval mortice" height="96">
```

An `<img>` has its own colour context: page CSS cannot recolour its internal
regions. For a decorative image beside a text label, use `alt=""` instead.

### Three-tone sprite — customise every tone

Copy `web/icons-multitone.svg` and use the following complete example on an
HTTP(S) page served from the same origin as the sprite. It draws dark primary ink
and two strengths of red. Each colour and opacity can be changed independently.

```html
<style>
  .revival-cut {
    display: inline-block;
    font-size: 96px;
    height: 1em;
    width: 0.529297em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Upright hollow quadrate with an oval mortice">
  <use href="collection/mackellar-hollow-quadrates-1885/web/icons.svg#mackellar-1885-p10-hollow-quadrate-upright"></use>
</svg>
```

Use the same secondary and tertiary colour and opacity for a two-tone appearance.
The defaults are primary 100%, secondary 55% and tertiary 25%; these are separate
vector regions, not a gradient. The tone assignments interpret the historical
impression. A transparent PNG of the default tones is also provided.

External SVG sprites can be blocked on `file://` pages. To customise tones on a
page opened from disk, open the individual SVG in a text editor, copy its complete
`<svg>…</svg>` markup into your HTML, and add `class="revival-cut"` to that SVG.
The same CSS above then applies to its inline paths. Keep its `viewBox` and paths.
The gallery itself uses inline SVG so its previews work directly from disk.

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts. Standard icon fonts show
the solid artwork; use the SVG examples above for three-tone artwork.

```html
<link rel="stylesheet" href="collection/mackellar-hollow-quadrates-1885/web/icons.css">
<span class="fr-icon fr-mackellar-1885-p10-hollow-quadrate-upright" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Upright hollow quadrate with an oval mortice</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
244 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Designer:** Historical foundry draughtsmen uncredited

**Observed:** The front-view cut diagrams show the separate engraved rules surrounding each open mortice.

**Interpreted or new:** The printing axes and outer sides are squared. Observed complementary impressions determine the rail counts, gauges and elliptical openings.

- [MacKellar, Smiths & Jordan, Eleventh Book of Specimens, 1878, Hollow Quadrates, p. 10](https://archive.org/details/eleventhbookofsp00mack/page/n19/mode/1up) — Original United States printing, public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, Eleventh Book of Specimens, 1885, Hollow Quadrates, p. 10](https://archive.org/details/cu31924032183760/page/n25/mode/1up) — Original United States printing, public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-hollow-quadrates-1885
python scripts/fontrevival.py sizecheck mackellar-hollow-quadrates-1885
python scripts/fontrevival.py check mackellar-hollow-quadrates-1885
python scripts/fontrevival.py glyph mackellar-hollow-quadrates-1885 uniE000
```
