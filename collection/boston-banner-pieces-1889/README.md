# Boston Banner Pieces 1889

Ribbon connectors, plate ends and rules from the Boston Type Foundry's Legend and Motto specimens.

![Historical scan beside the vector revival](specimens/preview.png)

**12 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/BostonBannerPieces1889-Regular.otf) · [TTF](fonts/BostonBannerPieces1889-Regular.ttf) · [WOFF2](web/BostonBannerPieces1889-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/boston-banner-pieces-1889-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/boston-banner-pieces-1889/svg/boston-1889-p169-banner-piece-02.svg"
     alt="Left scalloped plate end with vertical slot" height="96">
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
    width: 0.225000em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Left scalloped plate end with vertical slot">
  <use href="collection/boston-banner-pieces-1889/web/icons.svg#boston-1889-p169-banner-piece-02"></use>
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
<link rel="stylesheet" href="collection/boston-banner-pieces-1889/web/icons.css">
<span class="fr-icon fr-boston-1889-p169-banner-piece-02" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Left scalloped plate end with vertical slot</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
48 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Boston Type Foundry

**Designer:** Boston Type Foundry

**Observed:** Independently numbered plate, scroll and rule sorts on printed pages 168–169. Four matching standalone terminals remain in Boston Ornaments 1889.

**Interpreted or new:** The two ruled edges share a common height. The engravings and their line-weight differences follow the surviving impressions, with paper tone and neighbouring letters removed.

- [Specimen book from the Boston Type Foundry (1889), printed p. 168, archive leaf 174](https://archive.org/details/specimenbookfrom00unse/page/n174/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Specimen book from the Boston Type Foundry (1889), printed p. 169, archive leaf 175](https://archive.org/details/specimenbookfrom00unse/page/n175/mode/1up) — 1889 United States publication, public domain by age. The original Library of Congress scan and Internet Archive metadata are retained. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build boston-banner-pieces-1889
python scripts/fontrevival.py sizecheck boston-banner-pieces-1889
python scripts/fontrevival.py check boston-banner-pieces-1889
python scripts/fontrevival.py glyph boston-banner-pieces-1889 uniE000
```
