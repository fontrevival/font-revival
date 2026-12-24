# MacKellar Excelsior Flourished Initials 1892

Eleven script initials with intersecting hairlines, shaded strokes and sweeping lower loops.

![Historical scan beside the vector revival](specimens/preview.png)

**11 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarExcelsiorFlourishedInitials1892-Regular.otf) · [TTF](fonts/MacKellarExcelsiorFlourishedInitials1892-Regular.ttf) · [WOFF2](web/MacKellarExcelsiorFlourishedInitials1892-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-excelsior-flourished-initials-1892-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/mackellar-excelsior-flourished-initials-1892/svg/mackellar-1892-excelsior-initial-a.svg"
     alt="Excelsior flourished initial A" height="96">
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
    width: 1.261000em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Excelsior flourished initial A">
  <use href="collection/mackellar-excelsior-flourished-initials-1892/web/icons.svg#mackellar-1892-excelsior-initial-a"></use>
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
<link rel="stylesheet" href="collection/mackellar-excelsior-flourished-initials-1892/web/icons.css">
<span class="fr-icon fr-mackellar-1892-excelsior-initial-a" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Excelsior flourished initial A</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
150 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan

**Designer:** Alexander Kay

**Observed:** The two sets of capitals in the 42-point script on page 50a of the Compact Book of Specimens include flourished A, C and P. The earlier Four-Line Small Pica has the same A and P with H, I and N. Look for B, D, O, R and T at the start of words in the billhead and check lines.

**Interpreted or new:** Each outline follows the changing width of the strokes in the printed initial. Repeated impressions supply fine details at the crossings. The page tilt is removed. Surrounding letters, type sizes and word spacing are excluded.

- [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n53, printed page 50a](https://archive.org/details/specimensofprint00mackrich/page/n53/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
- [The Printers’ Handy Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1876, archive n39, printed page 36](https://archive.org/details/printershandyboo00mack/page/n39/mode/1up) — United States publication of 1876. Public domain by age. Library of Congress copy. [Rights basis](https://archive.org/details/printershandyboo00mack).
- [Card and Billhead Logotypes, Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n627, printed page 725](https://archive.org/details/eleventhbookofsp00mack/page/n627/mode/1up) — United States original published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [Check Lines, Eleventh Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1878, archive n633, printed page 728](https://archive.org/details/eleventhbookofsp00mack/page/n633/mode/1up) — United States original published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [Excelsior Scripts, Eleventh Book of Specimens, MacKellar, Smiths & Jordan, 1878, printed page 53](https://archive.org/details/eleventhbookofsp00mack/page/n51/mode/1up) — United States original published in 1878, public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [Excelsior Scripts, MacKellar, Smiths & Jordan, 1885, printed page 53](https://archive.org/details/cu31924032183760/page/n57/mode/1up) — United States publication of 1885. Public domain by age. Cornell University copy. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, 1885, p. 728, Check Lines.](https://archive.org/details/cu31924032183760/page/n813/mode/1up) — United States original published in 1885, public domain. [Rights basis](https://archive.org/details/cu31924032183760).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-excelsior-flourished-initials-1892
python scripts/fontrevival.py sizecheck mackellar-excelsior-flourished-initials-1892
python scripts/fontrevival.py check mackellar-excelsior-flourished-initials-1892
python scripts/fontrevival.py glyph mackellar-excelsior-flourished-initials-1892 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
