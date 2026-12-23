# Marder Luse Combination Borders 1890

Corners and repeating tiles from the Great Primer and Double Pica combination borders on page 440 and the pointed arch of No. 12 on page 453.

![Historical scan beside the vector revival](specimens/preview.png)

**6 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MarderLuseCombinationBorders1890-Regular.otf) · [TTF](fonts/MarderLuseCombinationBorders1890-Regular.ttf) · [WOFF2](web/MarderLuseCombinationBorders1890-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/marder-luse-combination-borders-1890-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/marder-luse-combination-borders-1890/svg/marder-luse-1890-p450-combination-91-repeat.svg"
     alt="Twelve slanting rays in a square" height="96">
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
    width: 0.781250em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Twelve slanting rays in a square">
  <use href="collection/marder-luse-combination-borders-1890/web/icons.svg#marder-luse-1890-p450-combination-91-repeat"></use>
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
<link rel="stylesheet" href="collection/marder-luse-combination-borders-1890/web/icons.css">
<span class="fr-icon fr-marder-luse-1890-p450-combination-91-repeat" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Twelve slanting rays in a square</span>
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

**Foundry:** Marder, Luse & Co., Chicago

**Designer:** Historical engravers uncredited

**Observed:** No. 91 uses a single square on all three sides of its setting. Nos. 22 and 23 each pair a corner with a different repeat. The fan in No. 22 is half as wide again as its corner. In No. 12 the two rising stems of character 5 meet in a point, visible in the loose sort and in all four directions around the frame.

**Interpreted or new:** Fit the rays, pointed leaves, hatching and dots to repeated impressions in the three settings. Align the end rules of adjoining tiles. Fine tapers, the shadings between rays and the spacing of the engraved lines are approximate. Use the 28 repetitions around the frame to follow the turns of the pointed arch. Centre the diamond above its rule.

- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 450, printed page 440.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=450) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 463, printed page 453.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=463) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build marder-luse-combination-borders-1890
python scripts/fontrevival.py sizecheck marder-luse-combination-borders-1890
python scripts/fontrevival.py check marder-luse-combination-borders-1890
python scripts/fontrevival.py glyph marder-luse-combination-borders-1890 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
