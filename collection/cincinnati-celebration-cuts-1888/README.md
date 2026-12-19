# Cincinnati Celebration Cuts 1888

Thirty-seven cuts for cards and announcements, including winged messengers, wedding scenes, a Christmas dinner and a butterfly.

![Historical scan beside the vector revival](specimens/preview.png)

**37 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/CincinnatiCelebrationCuts1888-Regular.otf) · [TTF](fonts/CincinnatiCelebrationCuts1888-Regular.ttf) · [WOFF2](web/CincinnatiCelebrationCuts1888-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/cincinnati-celebration-cuts-1888-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/cincinnati-celebration-cuts-1888/svg/multitone/cincinnati-1888-p243-cut-1672.svg"
     alt="Child raising a goblet in a broken eggshell" height="96">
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
    width: 0.947000em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Child raising a goblet in a broken eggshell">
  <use href="collection/cincinnati-celebration-cuts-1888/web/icons-multitone.svg#cincinnati-1888-p243-cut-1672"></use>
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
<link rel="stylesheet" href="collection/cincinnati-celebration-cuts-1888/web/icons.css">
<span class="fr-icon fr-cincinnati-1888-p243-cut-1672" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Child raising a goblet in a broken eggshell</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
126 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Cincinnati Type Foundry

**Designer:** Historical engravers uncredited

**Observed:** The open fans, scrolls and garlands can take a short message or initials. The trumpet and cloud appear again with a printed message on the small orders notice. A swallowtail from the later insect sheet also decorates the title of the Cut Department.

**Interpreted or new:** Contours follow the printed ink. The tracing record identifies the crop and any cleaning or rotation for each design.

- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 243, printed page 21.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=243) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 244, printed page 22.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=244) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 245, printed page 23.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=245) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 246, printed page 22.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=246) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 247, printed page 23.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=247) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 244, Google PDF page 245, image 1950, printed page 22.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=244) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 244, Google PDF page 245, image 1951, printed page 22.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=244) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 244, Google PDF page 245, image 1952, printed page 22.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=244) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 244, Google PDF page 245, image 1953, printed page 22.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=244) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 244, Google PDF page 245, image 1956, printed page 22.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=244) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 244, Google PDF page 245, image 1959, printed page 22.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=244) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 245, Google PDF page 246, image 1966, printed page 23.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=245) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 245, Google PDF page 246, image 1967, printed page 23.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=245) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 245, Google PDF page 246, image 1977, printed page 23.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=245) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 246, Google PDF page 247, image 1991, printed page 22.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=246) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 246, Google PDF page 247, image 1993, printed page 22.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=246) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 247, Google PDF page 248, image 2004, printed page 23.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=247) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 247, Google PDF page 248, image 2005, printed page 23.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=247) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 247, Google PDF page 248, image 2006, printed page 23.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=247) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 247, Google PDF page 248, image 2007, printed page 23.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=247) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 247, Google PDF page 248, image 2008, printed page 23.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=247) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 247, Google PDF page 248, image 2009, printed page 23.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=247) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 247, Google PDF page 248, image 2011, printed page 23.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=247) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).
- [The Seventeenth Book of Specimens from the Cincinnati Type Foundry, 1888. New York Public Library copy, HathiTrust page 280, Google PDF page 281, image 2490, printed page 56.](https://hdl.handle.net/2027/nyp.33433006348324?urlappend=%3Bseq=280) — Original United States printing published in Cincinnati in 1888. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433006348324).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build cincinnati-celebration-cuts-1888
python scripts/fontrevival.py sizecheck cincinnati-celebration-cuts-1888
python scripts/fontrevival.py check cincinnati-celebration-cuts-1888
python scripts/fontrevival.py glyph cincinnati-celebration-cuts-1888 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
