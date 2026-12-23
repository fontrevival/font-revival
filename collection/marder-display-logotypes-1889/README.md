# Marder Display Logotypes 1889

Joined words, initials and commercial abbreviations from Critic, Octagon and Spinner Script.

![Historical scan beside the vector revival](specimens/preview.png)

**8 icon(s) · Version 1.002 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MarderDisplayLogotypes1889-Regular.otf) · [TTF](fonts/MarderDisplayLogotypes1889-Regular.ttf) · [WOFF2](web/MarderDisplayLogotypes1889-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/marder-display-logotypes-1889-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/marder-display-logotypes-1889/svg/marder-luse-1889-p47-critic-the.svg"
     alt="Critic THE logotype" height="96">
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
    width: 0.909000em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Critic THE logotype">
  <use href="collection/marder-display-logotypes-1889/web/icons.svg#marder-luse-1889-p47-critic-the"></use>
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
<link rel="stylesheet" href="collection/marder-display-logotypes-1889/web/icons.css">
<span class="fr-icon fr-marder-luse-1889-p47-critic-the" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Critic THE logotype</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
54 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Marder, Luse & Co., Chicago

**Designer:** Marder, Luse & Co.

**Observed:** Eight independently cast logotypes in the 1889 display specimens. The interlaced CH and the fine curves in Spinner Script & Co. also appear in the 1890 catalogue.

**Interpreted or new:** The Spinner Script & Co. combines the uninterrupted curves on page 389 of the 1890 catalogue with the separate stop on page 70 of the 1889 book. The superior th on the 1889 page takes its broken rising join from page 388 of the 1890 book. Each sort keeps its original private-use codepoint and advance. Fit straight segments to the Octagon logotypes, preserving the inclination of the stems and the separate stop.

- [Marder, Luse & Co. (1889), Critic, printed p. 47](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080&seq=53) — Original United States foundry specimen in the public domain by age. [Rights basis](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080).
- [Marder, Luse & Co. (1889), Octagon, printed p. 51](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080&seq=57) — Original United States foundry specimen in the public domain by age. [Rights basis](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080).
- [Marder, Luse & Co. (1889), Spinner Script, printed p. 70](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080&seq=76) — Original United States foundry specimen in the public domain by age. [Rights basis](https://babel.hathitrust.org/cgi/pt?id=nyp.33433000824080).
- [Marder, Luse & Co. (1890), Critic, printed p. 357](https://babel.hathitrust.org/cgi/pt?id=mdp.39015033790497&seq=365) — Original United States foundry specimen in the public domain by age. [Rights basis](https://babel.hathitrust.org/cgi/pt?id=mdp.39015033790497).
- [Marder, Luse & Co. (1890), Spinner Script, printed p. 389](https://babel.hathitrust.org/cgi/pt?id=mdp.39015033790497&seq=397) — Original United States foundry specimen in the public domain by age. [Rights basis](https://babel.hathitrust.org/cgi/pt?id=mdp.39015033790497).
- [Marder, Luse & Co. (1890), Spinner Script, printed p. 388](https://babel.hathitrust.org/cgi/pt?id=mdp.39015033790497&seq=396) — Original United States foundry specimen in the public domain by age. [Rights basis](https://babel.hathitrust.org/cgi/pt?id=mdp.39015033790497).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 362, printed page 354.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=362) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build marder-display-logotypes-1889
python scripts/fontrevival.py sizecheck marder-display-logotypes-1889
python scripts/fontrevival.py check marder-display-logotypes-1889
python scripts/fontrevival.py glyph marder-display-logotypes-1889 uniE000
```
