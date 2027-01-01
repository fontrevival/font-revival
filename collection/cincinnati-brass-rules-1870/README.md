# Cincinnati Brass Rules 1870

Five brass rules with upright blocks, alternating dots and bars, waves, curved links and scallops.

![Historical scan beside the vector revival](specimens/preview.png)

**5 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/CincinnatiBrassRules1870-Regular.otf) · [TTF](fonts/CincinnatiBrassRules1870-Regular.ttf) · [WOFF2](web/CincinnatiBrassRules1870-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/cincinnati-brass-rules-1870-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/cincinnati-brass-rules-1870/svg/cincinnati-1870-p197-brass-rule-146.svg"
     alt="Seven rounded lobes beneath a hairline" height="96">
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
    width: 1.305000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Seven rounded lobes beneath a hairline">
  <use href="collection/cincinnati-brass-rules-1870/web/icons.svg#cincinnati-1870-p197-brass-rule-146"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/cincinnati-brass-rules-1870/web/icons.css">
<span class="fr-icon fr-cincinnati-1870-p197-brass-rule-146" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Seven rounded lobes beneath a hairline</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
208 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Cincinnati Type Foundry

**Designer:** Historical engravers uncredited

**Observed:** The specimen shows these patterns in long numbered strips and lists several sizes of the same rule.

**Interpreted or new:** Contours follow the printed ink. The tracing record identifies the crop and any cleaning or rotation for each design. Average the corresponding edges in the repeating brass runs. Fine line weights, worn turns and the corners of the printed strokes are approximate.

- [The Cincinnati Type Foundry Co.’s Specimen and Price-List, 1870. New York Public Library copy, HathiTrust PDF page 197](https://hdl.handle.net/2027/nyp.33433000823397?urlappend=%3Bseq=197) — United States edition published in Cincinnati in 1870. The original printing is in the public domain. [Rights basis](https://hdl.handle.net/2027/nyp.33433000823397).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 500, printed page 490.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=500) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 498, printed page 488.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=498) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build cincinnati-brass-rules-1870
python scripts/fontrevival.py sizecheck cincinnati-brass-rules-1870
python scripts/fontrevival.py check cincinnati-brass-rules-1870
python scripts/fontrevival.py glyph cincinnati-brass-rules-1870 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
