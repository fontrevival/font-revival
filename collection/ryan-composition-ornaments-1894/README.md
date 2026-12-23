# Ryan Composition Ornaments 1894

Independent terminals, rosettes, word signs and ornaments used to compose named faces in the 1894 John Ryan Foundry specimen.

![Historical scan beside the vector revival](specimens/preview.png)

**32 icon(s) · Version 1.003 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/RyanCompositionOrnaments1894-Regular.otf) · [TTF](fonts/RyanCompositionOrnaments1894-Regular.ttf) · [WOFF2](web/RyanCompositionOrnaments1894-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/ryan-composition-ornaments-1894-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/ryan-composition-ornaments-1894/svg/ryan-1894-p84-monumental-divider.svg"
     alt="Monumental specimen. Three-lozenge reversed-center divider" height="96">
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
<svg class="revival-cut" role="img" aria-label="Monumental specimen. Three-lozenge reversed-center divider">
  <use href="collection/ryan-composition-ornaments-1894/web/icons.svg#ryan-1894-p84-monumental-divider"></use>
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
<link rel="stylesheet" href="collection/ryan-composition-ornaments-1894/web/icons.css">
<span class="fr-icon fr-ryan-1894-p84-monumental-divider" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Monumental specimen. Three-lozenge reversed-center divider</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
128 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** John Ryan Foundry, Baltimore

**Designer:** Historical designer where identified

**Observed:** Complete independent impressions from the Library of Congress copy of John Ryan Foundry’s 1894 specimen. The inventory links the original leaves, crop boxes and historical settings.

**Interpreted or new:** Outline traces of the native ink preserve cast proportions and ornamental detail. Thresholds and removal of adjacent item numerals are recorded in the source recipes. Recover the fine coils and pointed shaft of the Utopian terminal. The widths of the fine strokes are approximate.

- [Latest and Standard Faces in Type, printed p. 84](https://archive.org/details/lateststandardfa00ryan/page/n90/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 90](https://archive.org/details/lateststandardfa00ryan/page/n96/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 91](https://archive.org/details/lateststandardfa00ryan/page/n97/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 210](https://archive.org/details/lateststandardfa00ryan/page/n216/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 10](https://archive.org/details/lateststandardfa00ryan/page/n16/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 97](https://archive.org/details/lateststandardfa00ryan/page/n103/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 98](https://archive.org/details/lateststandardfa00ryan/page/n104/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 99](https://archive.org/details/lateststandardfa00ryan/page/n105/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 101](https://archive.org/details/lateststandardfa00ryan/page/n107/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 103](https://archive.org/details/lateststandardfa00ryan/page/n109/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 108](https://archive.org/details/lateststandardfa00ryan/page/n114/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 111](https://archive.org/details/lateststandardfa00ryan/page/n117/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 112](https://archive.org/details/lateststandardfa00ryan/page/n118/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 121](https://archive.org/details/lateststandardfa00ryan/page/n127/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 130](https://archive.org/details/lateststandardfa00ryan/page/n136/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 131](https://archive.org/details/lateststandardfa00ryan/page/n137/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 134](https://archive.org/details/lateststandardfa00ryan/page/n140/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 141](https://archive.org/details/lateststandardfa00ryan/page/n147/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 222](https://archive.org/details/lateststandardfa00ryan/page/n228/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 110](https://archive.org/details/lateststandardfa00ryan/page/n116/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 125](https://archive.org/details/lateststandardfa00ryan/page/n131/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Abridged Specimen Book of Printing Type from Marder, Luse & Co., Type Founders, Chicago, Ill., 1889. New York Public Library copy, HathiTrust page 47, printed page 41.](https://hdl.handle.net/2027/nyp.33433000824080?urlappend=%3Bseq=47) — Original United States printing published in Chicago in 1889. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000824080).
- [Abridged Specimen Book of Printing Type from Marder, Luse & Co., Type Founders, Chicago, Ill., 1889. New York Public Library copy, HathiTrust page 59, printed page 53.](https://hdl.handle.net/2027/nyp.33433000824080?urlappend=%3Bseq=59) — Original United States printing published in Chicago in 1889. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000824080).
- [Abridged Specimen Book of Printing Type from Marder, Luse & Co., Type Founders, Chicago, Ill., 1889. New York Public Library copy, HathiTrust page 68, printed page 62.](https://hdl.handle.net/2027/nyp.33433000824080?urlappend=%3Bseq=68) — Original United States printing published in Chicago in 1889. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000824080).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 345, printed page 337.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=345) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 347, printed page 339.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=347) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 430, printed page 422.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=430) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build ryan-composition-ornaments-1894
python scripts/fontrevival.py sizecheck ryan-composition-ornaments-1894
python scripts/fontrevival.py check ryan-composition-ornaments-1894
python scripts/fontrevival.py glyph ryan-composition-ornaments-1894 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
