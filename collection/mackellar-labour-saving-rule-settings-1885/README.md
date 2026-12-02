# MacKellar Labour-Saving Rule Settings 1885

Geometric settings composed with brass rule, including stepped dotted stars, ruled diamonds, shaded panels and mitred crosses. Includes the broken-wave rule sold as No. 264.

![Historical scan beside the vector revival](specimens/preview.png)

**10 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarLabourSavingRuleSettings1885-Regular.otf) · [TTF](fonts/MacKellarLabourSavingRuleSettings1885-Regular.ttf) · [WOFF2](web/MacKellarLabourSavingRuleSettings1885-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-labour-saving-rule-settings-1885-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/mackellar-labour-saving-rule-settings-1885/svg/mackellar-1885-rule-setting-217.svg"
     alt="Stepped star of dotted rules around a solid cross" height="96">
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
    width: 0.837891em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Stepped star of dotted rules around a solid cross">
  <use href="collection/mackellar-labour-saving-rule-settings-1885/web/icons.svg#mackellar-1885-rule-setting-217"></use>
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
<link rel="stylesheet" href="collection/mackellar-labour-saving-rule-settings-1885/web/icons.css">
<span class="fr-icon fr-mackellar-1885-rule-setting-217" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Stepped star of dotted rules around a solid cross</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
196 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan, Philadelphia

**Designer:** Historical compositors uncredited

**Observed:** Both the 1878 and 1885 editions show the same eighteen arrangements on printed pages 14 and 15. The earlier impression preserves the fine shading rules and the full field of points around both crosses. No. 264 on p. 21 has two separate, alternately inclined strokes per repeat in both editions.

**Interpreted or new:** Rule faces, mitres, dash axes and endpoints are registered to the photographed settings. Dotted and broken rules retain the positions and differing profiles of the repeated marks. Four complete repeats form the digital setting of No. 264.

- [MacKellar, Smiths & Jordan, Eleventh Book, 1878, Labour-Saving Rule, printed p. 14](https://archive.org/details/eleventhbookofsp00mack/page/n21/mode/1up) — Original United States printing, public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, Eleventh Book, 1885, Labour-Saving Rule, printed p. 14](https://archive.org/details/cu31924032183760/page/n27/mode/1up) — Original United States printing, public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, Eleventh Book, 1878, Labour-Saving Rule, printed p. 15](https://archive.org/details/eleventhbookofsp00mack/page/n23/mode/1up) — Original United States printing, public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, Eleventh Book, 1885, Labour-Saving Rule, printed p. 15](https://archive.org/details/cu31924032183760/page/n29/mode/1up) — Original United States printing, public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, Eleventh Book, 1878, Brass Rules, printed p. 21](https://archive.org/details/eleventhbookofsp00mack/page/n25/mode/1up) — Original United States printing, public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, Eleventh Book, 1885, Brass Rules, printed p. 21](https://archive.org/details/cu31924032183760/page/n31/mode/1up) — Original United States printing, public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-labour-saving-rule-settings-1885
python scripts/fontrevival.py sizecheck mackellar-labour-saving-rule-settings-1885
python scripts/fontrevival.py check mackellar-labour-saving-rule-settings-1885
python scripts/fontrevival.py glyph mackellar-labour-saving-rule-settings-1885 uniE000
```
