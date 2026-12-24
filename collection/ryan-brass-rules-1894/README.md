# Ryan Brass Rules 1894

Distinct repeat profiles from the Ryan brass rule tables.

![Historical scan beside the vector revival](specimens/preview.png)

**30 icon(s) · Version 1.002 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/RyanBrassRules1894-Regular.otf) · [TTF](fonts/RyanBrassRules1894-Regular.ttf) · [WOFF2](web/RyanBrassRules1894-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/ryan-brass-rules-1894-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/ryan-brass-rules-1894/svg/ryan-1894-p12-brass-rule-65.svg"
     alt="Brass rule No. 65. Fine open dash row above bold square dashes" height="96">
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
    width: 1.356000em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Brass rule No. 65. Fine open dash row above bold square dashes">
  <use href="collection/ryan-brass-rules-1894/web/icons.svg#ryan-1894-p12-brass-rule-65"></use>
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
<link rel="stylesheet" href="collection/ryan-brass-rules-1894/web/icons.css">
<span class="fr-icon fr-ryan-1894-p12-brass-rule-65" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Brass rule No. 65. Fine open dash row above bold square dashes</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
192 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** John Ryan Foundry, Baltimore

**Designer:** Historical designer where identified

**Observed:** Complete independent impressions from the Library of Congress copy of John Ryan Foundry’s 1894 specimen. The inventory links the original leaves, crop boxes and historical settings.

**Interpreted or new:** Outline traces of the native ink preserve cast proportions and ornamental detail. Thresholds and removal of adjacent item numerals are recorded in the source recipes. In nine profiles the observed spacings determine level lines, regular dashes, continuous waves and the square turns of the white fret. Very thin strokes and the incomplete ends have estimated widths. Average the corresponding edges in the repeating brass runs. Fine line weights, worn turns and the corners of the printed strokes are approximate.

- [Latest and Standard Faces in Type, printed p. 12](https://archive.org/details/lateststandardfa00ryan/page/n18/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 13](https://archive.org/details/lateststandardfa00ryan/page/n19/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 500, printed page 490.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=500) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 499, printed page 489.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=499) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 501, printed page 491.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=501) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build ryan-brass-rules-1894
python scripts/fontrevival.py sizecheck ryan-brass-rules-1894
python scripts/fontrevival.py check ryan-brass-rules-1894
python scripts/fontrevival.py glyph ryan-brass-rules-1894 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
