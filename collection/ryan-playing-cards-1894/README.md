# Ryan Playing Cards 1894

A complete deck of engraved playing cards with open diamonds and hearts, solid clubs and spades, twelve single-ended court figures and a wreath around the ace of spades.

![Historical scan beside the vector revival](specimens/preview.png)

**52 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/RyanPlayingCards1894-Regular.otf) · [TTF](fonts/RyanPlayingCards1894-Regular.ttf) · [WOFF2](web/RyanPlayingCards1894-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/ryan-playing-cards-1894-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/ryan-playing-cards-1894/svg/ryan-1894-p378-ace-of-diamonds.svg"
     alt="Ace of diamonds" height="96">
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
    width: 0.611816em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Ace of diamonds">
  <use href="collection/ryan-playing-cards-1894/web/icons.svg#ryan-1894-p378-ace-of-diamonds"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/ryan-playing-cards-1894/web/icons.css">
<span class="fr-icon fr-ryan-1894-p378-ace-of-diamonds" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Ace of diamonds</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
48 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** John Ryan Foundry, Baltimore

**Designer:** Individual engravers unidentified

**Observed:** The Card Pips plate shows all 52 cards in Series One. Each rank and suit has its own native impression, including the original pip arrangements and the different court engravings.

**Interpreted or new:** The contours follow the printing. Small measured rotations level the cards, and digital margins provide spacing. Thirteen optional three-tone engravings distinguish the recorded strengths of the original black ink.

- [John Ryan Foundry, Latest and Standard Faces in Type, Printers’ Tools and Machinery (September 1894), printed p. 378, archive leaf 284](https://archive.org/details/lateststandardfa00ryan/page/n284/mode/1up) — United States publication of 1894, in the public domain by age. Library of Congress copy digitized for Internet Archive. [Rights basis](https://archive.org/metadata/lateststandardfa00ryan).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build ryan-playing-cards-1894
python scripts/fontrevival.py sizecheck ryan-playing-cards-1894
python scripts/fontrevival.py check ryan-playing-cards-1894
python scripts/fontrevival.py glyph ryan-playing-cards-1894 uniE000
```
