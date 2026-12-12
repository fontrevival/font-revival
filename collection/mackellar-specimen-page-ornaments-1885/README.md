# MacKellar Specimen Page Ornaments 1885

Decorative corners, stops and scrolls used on the Philadelphia foundry’s frontispiece, instruction page, brass-braces plate and type specimen frames.

![Historical scan beside the vector revival](specimens/preview.png)

**14 icon(s) · Version 1.003 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarSpecimenPageOrnaments1885-Regular.otf) · [TTF](fonts/MacKellarSpecimenPageOrnaments1885-Regular.ttf) · [WOFF2](web/MacKellarSpecimenPageOrnaments1885-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-specimen-page-ornaments-1885-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/mackellar-specimen-page-ornaments-1885/svg/mackellar-1885-frontispiece-corner.svg"
     alt="Scrollwork and pointed leaves from the foundry frontispiece frame" height="96">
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
    width: 0.884000em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Scrollwork and pointed leaves from the foundry frontispiece frame">
  <use href="collection/mackellar-specimen-page-ornaments-1885/web/icons.svg#mackellar-1885-frontispiece-corner"></use>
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
<link rel="stylesheet" href="collection/mackellar-specimen-page-ornaments-1885/web/icons.css">
<span class="fr-icon fr-mackellar-1885-frontispiece-corner" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Scrollwork and pointed leaves from the foundry frontispiece frame</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
96 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan

**Designer:** Historical artists uncredited

**Observed:** The frontispiece has four repetitions of its pale engraved corner. The brass-braces plate surrounds the stock with interlaced corners, small heading ornaments and a paired scroll at the lower point. Three additional designs repeat at the corners of the type specimens on pages 226, 237 and 250. Two small ornaments occur in the round settings on the Hollow Quadrates plate in both editions. Four companion ornaments appear with Glyptic on the 1878 design patent and on the foundry’s 1878, 1885 and 1892 plates.

**Interpreted or new:** The Library of Congress 1878 impression supplies the pale frontispiece pattern. The black ornaments follow the Cornell 1885 edition. The foliate ending is isolated from the two adjacent ruled lines.

- [Eleventh Book of Specimens, 1878. Foundry frontispiece. Archive n8](https://archive.org/details/eleventhbookofsp00mack/page/n8/mode/1up) — United States book published in 1878, original printing in the public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [Eleventh Book of Specimens, 1885. Specimen-book instructions. Archive n10](https://archive.org/details/cu31924032183760/page/n10/mode/1up) — United States book published in 1885, original printing in the public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, 1885. Brass Braces and Ornamental Dashes, printed p. 34. Archive n39](https://archive.org/details/cu31924032183760/page/n39/mode/1up) — United States book published in 1885, original printing in the public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, 1885. Foundry frontispiece. Archive n9](https://archive.org/details/cu31924032183760/page/n9/mode/1up) — United States book published in 1885, original printing in the public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, 1885. Specimen title. Archive n12](https://archive.org/details/cu31924032183760/page/n12/mode/1up) — United States book published in 1885, original printing in the public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, 1878. Brass Braces and Ornamental Dashes, printed p. 34. Archive n33](https://archive.org/details/eleventhbookofsp00mack/page/n33/mode/1up) — United States book published in 1878, original printing in the public domain. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [Eleventh Book of Specimens, 1885, printed p. 226, border](https://archive.org/details/cu31924032183760/page/n315/mode/1up) — United States book published in 1885, original printing in the public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, 1885, printed p. 237, border](https://archive.org/details/cu31924032183760/page/n323/mode/1up) — United States book published in 1885, original printing in the public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [Eleventh Book of Specimens, 1885, printed p. 250, border](https://archive.org/details/cu31924032183760/page/n333/mode/1up) — United States book published in 1885, original printing in the public domain. [Rights basis](https://archive.org/details/cu31924032183760).
- [MacKellar, Smiths & Jordan, Eleventh Book of Specimens, 1878, Hollow Quadrates, p. 10](https://archive.org/details/eleventhbookofsp00mack/page/n19/mode/1up) — Original United States printing, public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [MacKellar, Smiths & Jordan, Eleventh Book of Specimens, 1885, Hollow Quadrates, p. 10](https://archive.org/details/cu31924032183760/page/n25/mode/1up) — Original United States printing, public domain by age. [Rights basis](https://archive.org/details/cu31924032183760).
- [Herman Ihlenburg, US Design Patent 10,517, March 12, 1878, signed grant](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D010517) — Original United States specimen or signed grant published in 1878–1892, public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D010517).
- [Native sheet from US Design Patent 10,517](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D010517) — Original United States specimen or signed grant published in 1878–1892, public domain by age. [Rights basis](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/D010517).
- [Eleventh Book of Specimens (1878), Glyptic and Monastic Shaded, p. 374](https://archive.org/details/eleventhbookofsp00mack/page/n377/mode/1up) — Original United States specimen or signed grant published in 1878–1892, public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack/page/n377/mode/1up).
- [Eleventh Book of Specimens (1885), Glyptic, p. 374](https://archive.org/details/cu31924032183760/page/n453/mode/1up) — Original United States specimen or signed grant published in 1878–1892, public domain by age. [Rights basis](https://archive.org/details/cu31924032183760/page/n453/mode/1up).
- [Specimens of Printing Types (1892), Glyptic, p. 262](https://archive.org/details/specimensofprint00mackrich/page/n230/mode/1up) — Original United States specimen or signed grant published in 1878–1892, public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich/page/n230/mode/1up).
- [Eleventh Book of Specimens (1878), preface and foundry signature](https://archive.org/details/eleventhbookofsp00mack/page/n13/mode/1up) — United States original, published 1878. Public domain by age. [Rights basis](https://archive.org/details/eleventhbookofsp00mack).
- [The Cincinnati Type Foundry Co.’s Specimen and Price-List, 1870. New York Public Library copy, HathiTrust PDF page 195](https://hdl.handle.net/2027/nyp.33433000823397?urlappend=%3Bseq=195) — United States edition published in Cincinnati in 1870. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000823397).
- [Fifteenth Book of Specimens (Compact Edition), Cincinnati Type Foundry, 1882, archive leaf n116](https://archive.org/details/fifteenthbookofs00cincrich/page/n116/mode/1up) — United States edition published in Cincinnati in 1882. The original printing is in the public domain. [Rights basis](https://archive.org/details/fifteenthbookofs00cincrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-specimen-page-ornaments-1885
python scripts/fontrevival.py sizecheck mackellar-specimen-page-ornaments-1885
python scripts/fontrevival.py check mackellar-specimen-page-ornaments-1885
python scripts/fontrevival.py glyph mackellar-specimen-page-ornaments-1885 uniE000
```
