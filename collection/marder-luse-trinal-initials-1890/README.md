# Marder Luse Trinal Initials 1890

Flourished capitals sold as initials with Trinal. Extended arms and feet carry the line of one letter over or under the next.

![Historical scan beside the vector revival](specimens/preview.png)

**33 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MarderLuseTrinalInitials1890-Regular.otf) · [TTF](fonts/MarderLuseTrinalInitials1890-Regular.ttf) · [WOFF2](web/MarderLuseTrinalInitials1890-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/marder-luse-trinal-initials-1890-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/marder-luse-trinal-initials-1890/svg/marder-luse-trinal-initial-a.svg"
     alt="Initial A with a crossing stroke and a trailing foot" height="96">
```

### Monochrome sprite

Serve the HTML and the sprite from the same website. Set the CSS `color`
property to change the ink. For a local file, use the individual SVG above.

```html
<style>
  .revival-cut {
    display: inline-block;
    font-size: 96px;
    height: 1em;
    width: 1.398000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Initial A with a crossing stroke and a trailing foot">
  <use href="collection/marder-luse-trinal-initials-1890/web/icons.svg#marder-luse-trinal-initial-a"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/marder-luse-trinal-initials-1890/web/icons.css">
<span class="fr-icon fr-marder-luse-trinal-initial-a" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Initial A with a crossing stroke and a trailing foot</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
70 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Marder, Luse & Co., Chicago

**Designer:** William F. Capitain

**Observed:** Two Chicago catalogues preserve twenty-three initials. Ten letters appear in two distinct drawings. Look for the loop at the joint of K, the two treatments of the bowl of P and the forked and rounded tails of Q.

**Interpreted or new:** Remove adjoining swashes from five crops, remove a spot beside W and close minute breaks at the returning stroke of P and the loop of K. All initials follow the two Chicago impressions.

- [Abridged Specimen Book of Printing Type from Marder, Luse & Co., Type Founders, Chicago, Ill., 1889. New York Public Library copy, HathiTrust page 62, printed page 56.](https://hdl.handle.net/2027/nyp.33433000824080?urlappend=%3Bseq=62) — Original United States printing published in Chicago in 1889. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000824080).
- [Abridged Specimen Book of Printing Type from Marder, Luse & Co., Type Founders, Chicago, Ill., 1889. New York Public Library copy, HathiTrust page 63, printed page 57.](https://hdl.handle.net/2027/nyp.33433000824080?urlappend=%3Bseq=63) — Original United States printing published in Chicago in 1889. The printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000824080).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 344, printed page 336.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=344) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 345, printed page 337.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=345) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build marder-luse-trinal-initials-1890
python scripts/fontrevival.py sizecheck marder-luse-trinal-initials-1890
python scripts/fontrevival.py check marder-luse-trinal-initials-1890
python scripts/fontrevival.py glyph marder-luse-trinal-initials-1890 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
