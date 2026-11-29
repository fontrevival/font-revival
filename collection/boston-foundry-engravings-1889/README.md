# Boston Foundry Engravings 1889

The Boston Type Foundry’s engraved building and the overlapping-coin copper alloy trade mark from the 1889 specimen.

![Historical scan beside the vector revival](specimens/preview.png)

**2 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/BostonFoundryEngravings1889-Regular.otf) · [TTF](fonts/BostonFoundryEngravings1889-Regular.ttf) · [WOFF2](web/BostonFoundryEngravings1889-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/boston-foundry-engravings-1889-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/boston-foundry-engravings-1889/svg/multitone/boston-1889-foundry-building.svg"
     alt="Boston Type Foundry at Milk and Kilby Streets" height="96">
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
    width: 0.809570em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Boston Type Foundry at Milk and Kilby Streets">
  <use href="collection/boston-foundry-engravings-1889/web/icons-multitone.svg#boston-1889-foundry-building"></use>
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
<link rel="stylesheet" href="collection/boston-foundry-engravings-1889/web/icons.css">
<span class="fr-icon fr-boston-1889-foundry-building" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Boston Type Foundry at Milk and Kilby Streets</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
512 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Boston Type Foundry and Central Type Foundry

**Designer:** Frontispiece signed Russell & Richardson, Boston; coin trade mark engraver unidentified

**Observed:** Two complete engravings. The frontispiece retains the shop signs, carriage scene, arched plate frame and engraver’s signature. The jobbing divider shows a distinct pair of overlapping coins and trade mark captions.

**Interpreted or new:** No pictorial components are invented. A measured rigid rotation aligns the frontispiece’s lower frame edge, and a detached paper mark outside the plate is omitted. Uniform scaling and three measured ink bands preserve the printed linework.

- [Boston Type Foundry specimen (1889), signed Russell & Richardson frontispiece, unnumbered; PDF p. 8, archive leaf 8](https://archive.org/details/specimenbookfrom00unse/page/n8/mode/1up) — 1889 United States publication, public domain by age. Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), overlapping coin trade mark, printed p. 73; PDF p. 79, archive leaf 79](https://archive.org/details/specimenbookfrom00unse/page/n79/mode/1up) — 1889 United States publication, public domain by age. Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), comparison witness of the existing ribbon emblem, printed p. 4; PDF p. 10, archive leaf 10](https://archive.org/details/specimenbookfrom00unse/page/n10/mode/1up) — 1889 United States publication, public domain by age. Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), comparison witness of the existing ribbon emblem, printed p. 57; PDF p. 63, archive leaf 63](https://archive.org/details/specimenbookfrom00unse/page/n63/mode/1up) — 1889 United States publication, public domain by age. Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build boston-foundry-engravings-1889
python scripts/fontrevival.py sizecheck boston-foundry-engravings-1889
python scripts/fontrevival.py check boston-foundry-engravings-1889
python scripts/fontrevival.py glyph boston-foundry-engravings-1889 uniE000
```

## Detailed icon fonts

The densest engravings use default OpenType `ccmp` shaping to assemble registered outline pieces. Each icon keeps one character code and its original advance width. This retains fine engraved detail while keeping each piece within renderer limits. Keep OpenType shaping enabled. Software that draws glyphs without shaping uses a simplified compatibility outline; use the SVG for full detail in those applications. The source manifest records each piece and the canonical drawing it belongs to.
