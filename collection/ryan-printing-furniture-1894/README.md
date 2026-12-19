# Ryan Printing Furniture 1894

Printshop cabinets, case racks, working stands, brackets, chases and proof presses.

![Historical scan beside the vector revival](specimens/preview.png)

**35 icon(s) · Version 1.002 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/RyanPrintingFurniture1894-Regular.otf) · [TTF](fonts/RyanPrintingFurniture1894-Regular.ttf) · [WOFF2](web/RyanPrintingFurniture1894-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/ryan-printing-furniture-1894-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/ryan-printing-furniture-1894/svg/multitone/ryan-1894-p413-dearing-city-book-stand.svg"
     alt="Dearing City Book Stand" height="96">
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
    width: 1.054000em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Dearing City Book Stand">
  <use href="collection/ryan-printing-furniture-1894/web/icons-multitone.svg#ryan-1894-p413-dearing-city-book-stand"></use>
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
<link rel="stylesheet" href="collection/ryan-printing-furniture-1894/web/icons.css">
<span class="fr-icon fr-ryan-1894-p413-dearing-city-book-stand" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Dearing City Book Stand</span>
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

**Foundry:** John Ryan Foundry, Baltimore

**Designer:** Historical engraver or manufacturer where identified

**Observed:** Registered ink impressions from complete original Library of Congress leaves.

**Interpreted or new:** Original outlines and proportions are preserved with local crop cleanup and black ink separation.

- [Latest and Standard Faces in Type, printed p. 413](https://archive.org/details/lateststandardfa00ryan/page/n319/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 414](https://archive.org/details/lateststandardfa00ryan/page/n320/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 415](https://archive.org/details/lateststandardfa00ryan/page/n321/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 416](https://archive.org/details/lateststandardfa00ryan/page/n322/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 417](https://archive.org/details/lateststandardfa00ryan/page/n323/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 418](https://archive.org/details/lateststandardfa00ryan/page/n324/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 419](https://archive.org/details/lateststandardfa00ryan/page/n325/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 421](https://archive.org/details/lateststandardfa00ryan/page/n327/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 422](https://archive.org/details/lateststandardfa00ryan/page/n328/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 423](https://archive.org/details/lateststandardfa00ryan/page/n329/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 424](https://archive.org/details/lateststandardfa00ryan/page/n330/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Latest and Standard Faces in Type, printed p. 425](https://archive.org/details/lateststandardfa00ryan/page/n331/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [Pacific Coast Blue Book, 1896, p. 53](https://archive.org/details/pacificcoastblue00amerrich/page/n57/mode/1up) — Original United States printing published in 1896, public domain. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 31, Google PDF page 32, image 212, printed page xxv.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=31) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build ryan-printing-furniture-1894
python scripts/fontrevival.py sizecheck ryan-printing-furniture-1894
python scripts/fontrevival.py check ryan-printing-furniture-1894
python scripts/fontrevival.py glyph ryan-printing-furniture-1894 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.

## Detailed engravings and font limits

SVG and the editable CFF master retain the full outlines. The OTF, TTF and webfonts use reviewed approximations for outlines exceeding font renderer limits. Their measurements and master fingerprints are recorded in `source/truetype-glyphs/`; see `source/METHOD.md` for display-size review.
