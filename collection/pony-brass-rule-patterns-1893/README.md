# Pony Brass Rule Patterns 1893

Engraved wave, scallop, slotted and diamond repetition patterns from the numbered Pony brass-rule plates.

![Historical scan beside the vector revival](specimens/preview.png)

**10 icon(s) · Version 1.001 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/PonyBrassRulePatterns1893-Regular.otf) · [TTF](fonts/PonyBrassRulePatterns1893-Regular.ttf) · [WOFF2](web/PonyBrassRulePatterns1893-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/pony-brass-rule-patterns-1893-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/pony-brass-rule-patterns-1893/svg/pony-1893-p363-rule-270.svg"
     alt="Brass Rule No. 270. Opposed waves with a heavier upper stroke" height="96">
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
    width: 0.829102em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Brass Rule No. 270. Opposed waves with a heavier upper stroke">
  <use href="collection/pony-brass-rule-patterns-1893/web/icons.svg#pony-1893-p363-rule-270"></use>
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
<link rel="stylesheet" href="collection/pony-brass-rule-patterns-1893/web/icons.css">
<span class="fr-icon fr-pony-1893-p363-rule-270" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Brass Rule No. 270. Opposed waves with a heavier upper stroke</span>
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

**Foundry:** Great Western Type Foundry, Barnhart Brothers & Spindler

**Designer:** Unidentified in the historical specimen

**Observed:** The original numbered designs and their source crop locations are recorded in the inventory.

**Interpreted or new:** The historical impressions supply the outlines and proportions. Digital tracing sets margins and smooths sampling edges. Average the corresponding edges in the repeating brass runs. Fine line weights, worn turns and the corners of the printed strokes are approximate.

- [Pony Specimen Book and Price List (1893–1894), printed p. 363, numbered ornament stock](https://books.google.com.au/books?id=WQdQAAAAYAAJ&focus=viewport&pg=PA363) — Nineteenth-century United States publication in the public domain. New York Public Library copy digitized by Google Books. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List (1893–1894), printed p. 364, numbered ornament stock](https://books.google.com.au/books?id=WQdQAAAAYAAJ&focus=viewport&pg=PA364) — Nineteenth-century United States publication in the public domain. New York Public Library copy digitized by Google Books. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List (1893–1894), printed p. 365, numbered ornament stock](https://books.google.com.au/books?id=WQdQAAAAYAAJ&focus=viewport&pg=PA365) — Nineteenth-century United States publication in the public domain. New York Public Library copy digitized by Google Books. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List (1893–1894), printed p. 366, numbered ornament stock](https://books.google.com.au/books?id=WQdQAAAAYAAJ&focus=viewport&pg=PA366) — Nineteenth-century United States publication in the public domain. New York Public Library copy digitized by Google Books. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Pony Specimen Book and Price List (1893–1894), printed p. 367, numbered ornament stock](https://books.google.com.au/books?id=WQdQAAAAYAAJ&focus=viewport&pg=PA367) — Nineteenth-century United States publication in the public domain. New York Public Library copy digitized by Google Books. [Rights basis](https://catalog.hathitrust.org/Record/008609009).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 499, printed page 489.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=499) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).
- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 500, printed page 490.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=500) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build pony-brass-rule-patterns-1893
python scripts/fontrevival.py sizecheck pony-brass-rule-patterns-1893
python scripts/fontrevival.py check pony-brass-rule-patterns-1893
python scripts/fontrevival.py glyph pony-brass-rule-patterns-1893 uniE000
```
