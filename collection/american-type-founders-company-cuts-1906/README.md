# American Type Founders Company Cuts 1906

Six illustrations from the American Line Type Book. A type maker, a woman holding a towel, three curling sprays, a tandem carriage, a meal by the hearth and a pair of armed men.

![Historical scan beside the vector revival](specimens/preview.png)

**6 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/AmericanTypeFoundersCompanyCuts1906-Regular.otf) · [TTF](fonts/AmericanTypeFoundersCompanyCuts1906-Regular.ttf) · [WOFF2](web/AmericanTypeFoundersCompanyCuts1906-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)

## Use in HTML

[Download the web bundle (ZIP)](downloads/american-type-founders-company-cuts-1906-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/american-type-founders-company-cuts-1906/svg/multitone/american-type-founders-company-1906-p380-cut-5785a.svg"
     alt="Woman holding a printer’s towel" height="96">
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
    width: 0.525879em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Woman holding a printer’s towel">
  <use href="collection/american-type-founders-company-cuts-1906/web/icons-multitone.svg#american-type-founders-company-1906-p380-cut-5785a"></use>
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
<link rel="stylesheet" href="collection/american-type-founders-company-cuts-1906/web/icons.css">
<span class="fr-icon fr-american-type-founders-company-1906-p380-cut-5785a" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Woman holding a printer’s towel</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
140 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** American Type Founders Company

**Designer:** Original artists uncredited

**Observed:** The Index and Price List of Cuts on page xviii lists No. 5785A twice. Page 380 shows a towel held by a woman, priced at one dollar. The driver and two horses on page 389 cost seventy-five cents. The three sprays under IRON on page 381 carry one number and one price.

**Interpreted or new:** Panel rules guide the alignment. The rectangular frames around the type maker have squared edges. Fine dots and fine lines follow the impressions. The light, medium and dark regions in the illustrations approximate the printed shading. The curling sprays are drawn in one ink.

- [American Type Founders Company, American Line Type Book, 1906, archive n22, printed page xviii](https://archive.org/details/americanlinetype00daysrich/page/n22/mode/1up) — United States publication of 1906. Public domain by age. [Rights basis](https://archive.org/details/americanlinetype00daysrich).
- [American Type Founders Company, American Line Type Book, 1906, archive n430, printed page 380](https://archive.org/details/americanlinetype00daysrich/page/n430/mode/1up) — United States publication of 1906. Public domain by age. [Rights basis](https://archive.org/details/americanlinetype00daysrich).
- [American Type Founders Company, American Line Type Book, 1906, archive n439, printed page 389](https://archive.org/details/americanlinetype00daysrich/page/n439/mode/1up) — United States publication of 1906. Public domain by age. [Rights basis](https://archive.org/details/americanlinetype00daysrich).
- [American Type Founders Company, American Line Type Book, 1906, archive n431, printed page 381](https://archive.org/details/americanlinetype00daysrich/page/n431/mode/1up) — United States publication of 1906. Public domain by age. [Rights basis](https://archive.org/details/americanlinetype00daysrich).
- [American Type Founders Company, American Line Type Book, 1906, archive n463, printed page 413](https://archive.org/details/americanlinetype00daysrich/page/n463/mode/1up) — United States publication of 1906. Public domain by age. [Rights basis](https://archive.org/details/americanlinetype00daysrich).
- [American Type Founders Company, American Line Type Book, 1906, archive n429, printed page 379](https://archive.org/details/americanlinetype00daysrich/page/n429/mode/1up) — United States publication of 1906. Public domain by age. [Rights basis](https://archive.org/details/americanlinetype00daysrich).
- [American Type Founders Company, American Line Type Book, 1906, archive n477, printed page 427](https://archive.org/details/americanlinetype00daysrich/page/n477/mode/1up) — United States publication of 1906. Public domain by age. [Rights basis](https://archive.org/details/americanlinetype00daysrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build american-type-founders-company-cuts-1906
python scripts/fontrevival.py sizecheck american-type-founders-company-cuts-1906
python scripts/fontrevival.py check american-type-founders-company-cuts-1906
python scripts/fontrevival.py glyph american-type-founders-company-cuts-1906 uniE000
```
