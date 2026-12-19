# Palmer and Rey Scroll Ornaments 1887

A lyre, mask, bowler hat, shield, decorated initial and three flourishes from the word scroll displays.

![Historical scan beside the vector revival](specimens/preview.png)

**8 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/PalmerandReyScrollOrnaments1887-Regular.otf) · [TTF](fonts/PalmerandReyScrollOrnaments1887-Regular.ttf) · [WOFF2](web/PalmerandReyScrollOrnaments1887-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/palmer-rey-scroll-ornaments-1887-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/palmer-rey-scroll-ornaments-1887/svg/multitone/palmer-rey-1887-n208-border-lyre.svg"
     alt="Lyre and laurel in a round medallion" height="96">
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
    width: 0.717500em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Lyre and laurel in a round medallion">
  <use href="collection/palmer-rey-scroll-ornaments-1887/web/icons-multitone.svg#palmer-rey-1887-n208-border-lyre"></use>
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
<link rel="stylesheet" href="collection/palmer-rey-scroll-ornaments-1887/web/icons.css">
<span class="fr-icon fr-palmer-rey-1887-n208-border-lyre" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Lyre and laurel in a round medallion</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
144 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Palmer & Rey

**Designer:** Historical engravers uncredited

**Observed:** An illustrated page shows the Word Scrolls in use. A lyre separates Dramatic and Festival. A small mask sits between the two parts of the fur company name. A bowler appears under the word Spring. Two arches and four corner flourishes surround Produce Merchants.

**Interpreted or new:** Use local thresholds to retain the seams within the lyre, flowers and mask. Remove the adjoining ribbon rules and letters from the capital C. Preserve the upper spiral, the small independent mark at the left and the fine descender. Cut the floral arch along its base above the double rule.

- [Palmer & Rey, Third Revised Specimen Book, 1887, archive leaf n208](https://archive.org/details/thirdrevisedspec00palmrich/page/n208/mode/1up) — Printed in San Francisco in 1887. The original printing is in the public domain in the United States. [Rights basis](https://archive.org/details/thirdrevisedspec00palmrich).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 231, Google PDF page 232, image 1753, printed page 9.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=231) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build palmer-rey-scroll-ornaments-1887
python scripts/fontrevival.py sizecheck palmer-rey-scroll-ornaments-1887
python scripts/fontrevival.py check palmer-rey-scroll-ornaments-1887
python scripts/fontrevival.py glyph palmer-rey-scroll-ornaments-1887 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
