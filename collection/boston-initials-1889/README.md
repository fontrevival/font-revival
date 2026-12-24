# Boston Initials 1889

Decorative spiral, leafy and geometric initials and their printing components from the Boston specimen of 1889.

![Historical scan beside the vector revival](specimens/preview.png)

**312 icon(s) · Version 1.002 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/BostonInitials1889-Regular.otf) · [TTF](fonts/BostonInitials1889-Regular.ttf) · [WOFF2](web/BostonInitials1889-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/boston-initials-1889-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/boston-initials-1889/svg/multitone/boston-1889-p237-art72-a.svg"
     alt="Spiral Art 72-point initial A" height="96">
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
    width: 0.493164em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Spiral Art 72-point initial A">
  <use href="collection/boston-initials-1889/web/icons-multitone.svg#boston-1889-p237-art72-a"></use>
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
<link rel="stylesheet" href="collection/boston-initials-1889/web/icons.css">
<span class="fr-icon fr-boston-1889-p237-art72-a" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Spiral Art 72-point initial A</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
64 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Boston Type Foundry

**Designer:** Individual designers and engravers unidentified

**Observed:** Individual decorative initials and combination pieces from pages 237–241 of the Boston specimen. The 25 designs of Series 11 and the 25 of Series 12 also appear in the MacKellar catalogues as the Thirty-First and Thirtieth Series. Both alphabets have a single initial between H and K.

**Interpreted or new:** Most outlines follow cleaned crops and cubic fits. Series 11 and 12 follow pen drawings corrected for the tilt of the three rows in each set. Their fine turns, joins, hatching and leaf tips are interpretations. The tones distinguish strokes by the strength of the impression. The three opacities are a modern treatment of a single printed ink. Names, tags, Private Use assignments, scale and bearings are editorial.

- [Specimen book from the Boston type foundry (1889), printed p. 237; PDF page 243, Internet Archive leaf 243](https://archive.org/details/specimenbookfrom00unse/page/237/mode/1up) — 1889 US publication; public domain in the United States under the maximum 95-year term. Library of Congress scan hosted by Internet Archive; its recorded assessment says the Library is unaware of copyright restrictions. Metadata and page map are retained locally. No modern redraw was used. [Rights basis](https://www.copyright.gov/circs/circ15a.pdf).
- [Specimen book from the Boston type foundry (1889), printed p. 238; PDF page 244, Internet Archive leaf 244](https://archive.org/details/specimenbookfrom00unse/page/238/mode/1up) — 1889 US publication; public domain in the United States under the maximum 95-year term. Library of Congress scan hosted by Internet Archive; its recorded assessment says the Library is unaware of copyright restrictions. Metadata and page map are retained locally. No modern redraw was used. [Rights basis](https://www.copyright.gov/circs/circ15a.pdf).
- [Specimen book from the Boston type foundry (1889), printed p. 239; PDF page 245, Internet Archive leaf 245](https://archive.org/details/specimenbookfrom00unse/page/239/mode/1up) — 1889 US publication; public domain in the United States under the maximum 95-year term. Library of Congress scan hosted by Internet Archive; its recorded assessment says the Library is unaware of copyright restrictions. Metadata and page map are retained locally. No modern redraw was used. [Rights basis](https://www.copyright.gov/circs/circ15a.pdf).
- [Specimen book from the Boston type foundry (1889), printed p. 240; PDF page 246, Internet Archive leaf 246](https://archive.org/details/specimenbookfrom00unse/page/240/mode/1up) — 1889 US publication; public domain in the United States under the maximum 95-year term. Library of Congress scan hosted by Internet Archive; its recorded assessment says the Library is unaware of copyright restrictions. Metadata and page map are retained locally. No modern redraw was used. [Rights basis](https://www.copyright.gov/circs/circ15a.pdf).
- [Specimen book from the Boston type foundry (1889), printed p. 241; PDF page 247, Internet Archive leaf 247](https://archive.org/details/specimenbookfrom00unse/page/241/mode/1up) — 1889 US publication; public domain in the United States under the maximum 95-year term. Library of Congress scan hosted by Internet Archive; its recorded assessment says the Library is unaware of copyright restrictions. Metadata and page map are retained locally. No modern redraw was used. [Rights basis](https://www.copyright.gov/circs/circ15a.pdf).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build boston-initials-1889
python scripts/fontrevival.py sizecheck boston-initials-1889
python scripts/fontrevival.py check boston-initials-1889
python scripts/fontrevival.py glyph boston-initials-1889 uniE000
```
