# MacKellar Mortised No. 2 Extensions 1884

Six rule and terminal designs made to extend or close the open right sides of Ihlenburg’s second Mortised initial alphabet.

![Historical scan beside the vector revival](specimens/preview.png)

**6 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarMortisedNo2Extensions1884-Regular.otf) · [TTF](fonts/MacKellarMortisedNo2Extensions1884-Regular.ttf) · [WOFF2](web/MacKellarMortisedNo2Extensions1884-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-mortised-no-2-extensions-1884-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, PNGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
<img src="collection/mackellar-mortised-no-2-extensions-1884/svg/american-type-founders-company-1896-p708-extension-1.svg"
     alt="Straight mortise extension rule" height="96">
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
    width: 0.859375em;
    vertical-align: middle;
    --fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Straight mortise extension rule">
  <use href="collection/mackellar-mortised-no-2-extensions-1884/web/icons.svg#american-type-founders-company-1896-p708-extension-1"></use>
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
<link rel="stylesheet" href="collection/mackellar-mortised-no-2-extensions-1884/web/icons.css">
<span class="fr-icon fr-american-type-founders-company-1896-p708-extension-1" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Straight mortise extension rule</span>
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

**Foundry:** The MacKellar, Smiths & Jordan Co., Philadelphia

**Designer:** Herman Ihlenburg

**Observed:** The 1892 foundry plate and 1896 collective plate number ten pieces. The original design patent D15,557 (1884) shows the same ten sorts beneath its alphabet. Two rules occur in opposite hands and one straight rule comes in three lengths.

**Interpreted or new:** Digital sidebearings and a common maximum dimension suit the individually sold cuts. Each drawing preserves its own source proportions.

- [American Type Founders Company, Specimens of Type (Philadelphia, 1896), Mortised No. 2 Extensions, printed p. 708, historical part 30, PDF page 4.](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-30-initials-publicdomain.pdf#page=4) — United States publication of 1896, public domain by age. Native historical page in the Garland facsimile digitized by CircuitousRoot. [Rights basis](https://www.circuitousroot.com/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/index.html).
- [The MacKellar, Smiths & Jordan Co., Specimens of Printing Types (Philadelphia, 1892), printed p. 481, archive leaf 389.](https://archive.org/details/specimensofprint00mackrich/page/n389/mode/1up) — United States publication of 1892, public domain by age. Digitized University of California Libraries copy. [Rights basis](https://archive.org/metadata/specimensofprint00mackrich).
- [Herman Ihlenburg, Design for Printing-Type, United States design patent 15,557, November 18, 1884, numbered extensions on drawing sheet 1.](https://patentimages.storage.googleapis.com/9f/af/07/604bd94ab4dcc6/USD15557.pdf) — United States design patent issued in 1884, public domain. [Rights basis](https://patents.google.com/patent/USD15557S/en).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-mortised-no-2-extensions-1884
python scripts/fontrevival.py sizecheck mackellar-mortised-no-2-extensions-1884
python scripts/fontrevival.py check mackellar-mortised-no-2-extensions-1884
python scripts/fontrevival.py glyph mackellar-mortised-no-2-extensions-1884 uniE000
```
