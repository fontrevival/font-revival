# Marder Luse Banquet Initials 1890

Thirteen decorated initials from the Banquet series, with spiral terminals and leaves shaded by fine vertical lines.

![Historical scan beside the vector revival](specimens/preview.png)

**13 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MarderLuseBanquetInitials1890-Regular.otf) · [TTF](fonts/MarderLuseBanquetInitials1890-Regular.ttf) · [WOFF2](web/MarderLuseBanquetInitials1890-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/marder-luse-banquet-initials-1890-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/marder-luse-banquet-initials-1890/svg/marder-luse-banquet-initial-a.svg"
     alt="Initial A with a sloping crossbar and a curled foot" height="96">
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
    width: 0.689453em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Initial A with a sloping crossbar and a curled foot">
  <use href="collection/marder-luse-banquet-initials-1890/web/icons.svg#marder-luse-banquet-initial-a"></use>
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
<link rel="stylesheet" href="collection/marder-luse-banquet-initials-1890/web/icons.css">
<span class="fr-icon fr-marder-luse-banquet-initial-a" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Initial A with a sloping crossbar and a curled foot</span>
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

**Foundry:** Marder, Luse & Co., Chicago

**Designer:** Historical engravers uncredited

**Observed:** Marder, Luse & Co. lists ornamental caps separately beside Banquet on page 348. Two Chicago titles and specimens from John Ryan and the American Type Founders Company show further initials. The latter credits the series to the Chicago foundry. In the Pacific Coast Blue Book, R opens Receipt on printed page 363.

**Interpreted or new:** The pen drawings follow the selected impressions, with repeated settings used to recover fine lines. The broken curves, thin terminals and individual strokes of the leaf shading are interpreted by hand. Only initials printed in full are included.

- [Marder, Luse & Co., Price List and Printers’ Purchasing Guide (1890), Banquet, printed p. 348](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=356) — University of Michigan copy. Public domain by age. HathiTrust lists the volume as public domain. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Marder, Luse & Co., Title page (1890), scan 7](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=7) — University of Michigan copy. Public domain by age. HathiTrust lists the volume as public domain. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Marder, Luse & Co., Specimens of Printing Types (1890), scan 185](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=185) — University of Michigan copy. Public domain by age. HathiTrust lists the volume as public domain. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Latest and Standard Faces in Type, printed p. 90](https://archive.org/details/lateststandardfa00ryan/page/n96/mode/1up) — United States edition, 1894, public domain. Library of Congress copy and scan. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).
- [American Type Founders Company, Collective Specimen Book, Banquet Series, printed p. 328, part 16 PDF page 32](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-16-devinne-etc-publicdomain.pdf#page=32) — Original United States plate published in 1895/6, public domain. CircuitousRoot scan from the Garland facsimile. The original historical page is retained. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [American Type Founders Company, Pacific Coast Blue Book (1896), Banquet, printed p. 363](https://archive.org/details/pacificcoastblue00amerrich/page/n367/mode/1up) — Original United States printing published in 1896, public domain by age. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build marder-luse-banquet-initials-1890
python scripts/fontrevival.py sizecheck marder-luse-banquet-initials-1890
python scripts/fontrevival.py check marder-luse-banquet-initials-1890
python scripts/fontrevival.py glyph marder-luse-banquet-initials-1890 uniE000
```
