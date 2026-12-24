# Boston Brass Ornaments 1889

Brass dashes, rules, braces, circles and ovals from the Boston Type Foundry price list of 1889.

![Historical scan beside the vector revival](specimens/preview.png)

**104 icon(s) · Version 1.005 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/BostonBrassOrnaments1889-Regular.otf) · [TTF](fonts/BostonBrassOrnaments1889-Regular.ttf) · [WOFF2](web/BostonBrassOrnaments1889-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/boston-brass-ornaments-1889-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/boston-brass-ornaments-1889/svg/boston-1889-p55-brass-dash-1.svg"
     alt="Three small beads with tapered outer shoulders, brass dash No. 1" height="96">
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
    width: 0.859375em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Three small beads with tapered outer shoulders, brass dash No. 1">
  <use href="collection/boston-brass-ornaments-1889/web/icons.svg#boston-1889-p55-brass-dash-1"></use>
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
<link rel="stylesheet" href="collection/boston-brass-ornaments-1889/web/icons.css">
<span class="fr-icon fr-boston-1889-p55-brass-dash-1" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Three small beads with tapered outer shoulders, brass dash No. 1</span>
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

**Foundry:** Boston Type Foundry, Boston

**Designer:** Boston Type Foundry, individual makers uncredited

**Observed:** Printing shapes from Boston's brass-rule price list include complete casts, observed runs of ruled stock and individually printed mitred corners. The native photographs retain historical sizes, source labels and related compositions.

**Interpreted or new:** No new ornamental figures. The artwork uses local paper correction, recorded caption and speck exclusion, measured rigid turns and uniform scaling. Repeat strips preserve observed consecutive periods. Strips have cropped ends. On page 55 the paired stops are fitted to common centres. The finished outlines retain the two separate dash series. The tips of the smallest arrows and the shapes of some beads are approximate. On pages 51 and 52 use the measured rail and hatch widths, wave pitches and tooth counts to level fourteen Boston profiles. The faintest connections and turning points are approximate.

- [Boston Type Foundry specimen (1889), Brass braces and newspaper rules; printed p. 49, PDF p. 55, archive leaf 55](https://archive.org/details/specimenbookfrom00unse/page/n55/mode/1up) — 1889 United States publication, public domain by age. Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Labor-saving brass rules; printed p. 50, PDF p. 56, archive leaf 56](https://archive.org/details/specimenbookfrom00unse/page/n56/mode/1up) — 1889 United States publication, public domain by age. Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), New series of brass rules; printed p. 51, PDF p. 57, archive leaf 57](https://archive.org/details/specimenbookfrom00unse/page/n57/mode/1up) — 1889 United States publication, public domain by age. Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Specimens and prices of brass rules; printed p. 52, PDF p. 58, archive leaf 58](https://archive.org/details/specimenbookfrom00unse/page/n58/mode/1up) — 1889 United States publication, public domain by age. Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Diagonal brass rules; printed p. 53, PDF p. 59, archive leaf 59](https://archive.org/details/specimenbookfrom00unse/page/n59/mode/1up) — 1889 United States publication, public domain by age. Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Vertical and lattice brass rules; printed p. 54, PDF p. 60, archive leaf 60](https://archive.org/details/specimenbookfrom00unse/page/n60/mode/1up) — 1889 United States publication, public domain by age. Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Lattice brass rules and fancy brass and job dashes; printed p. 55, PDF p. 61, archive leaf 61](https://archive.org/details/specimenbookfrom00unse/page/n61/mode/1up) — 1889 United States publication, public domain by age. Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Boston Type Foundry specimen (1889), Brass circles and ovals; printed p. 56, PDF p. 62, archive leaf 62](https://archive.org/details/specimenbookfrom00unse/page/n62/mode/1up) — 1889 United States publication, public domain by age. Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/specimenbookfrom00unse).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 492, printed page 482.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=492) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 499, printed page 489.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=499) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 500, printed page 490.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=500) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 498, printed page 488.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=498) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 497, printed page 487.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=497) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build boston-brass-ornaments-1889
python scripts/fontrevival.py sizecheck boston-brass-ornaments-1889
python scripts/fontrevival.py check boston-brass-ornaments-1889
python scripts/fontrevival.py glyph boston-brass-ornaments-1889 uniE000
```
