# MacKellar Grolier Initials 1892

Ten flourished initials from the Grolier Series. Long loops cross the stems and sweep below the words that follow.

![Historical scan beside the vector revival](specimens/preview.png)

**10 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MacKellarGrolierInitials1892-Regular.otf) · [TTF](fonts/MacKellarGrolierInitials1892-Regular.ttf) · [WOFF2](web/MacKellarGrolierInitials1892-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/mackellar-grolier-initials-1892-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/mackellar-grolier-initials-1892/svg/mackellar-1892-grolier-b.svg"
     alt="Grolier initial B with a double notch in the long tail" height="96">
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
    width: 1.190500em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Grolier initial B with a double notch in the long tail">
  <use href="collection/mackellar-grolier-initials-1892/web/icons.svg#mackellar-1892-grolier-b"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/mackellar-grolier-initials-1892/web/icons.css">
<span class="fr-icon fr-mackellar-1892-grolier-b" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Grolier initial B with a double notch in the long tail</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
110 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** MacKellar, Smiths & Jordan

**Designer:** Historical engravers uncredited

**Observed:** The Compact Book sets the initials in larger bodies at the heads of words. The paired marks beneath B and T lean to the right at the top. The marks on U lean to the left.

**Interpreted or new:** The outlines interpret the thinnest joins and remove neighbouring letters. The description of the initial in Important follows the word. Its identity as a separate sort is uncertain.

- [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n56, printed page 52](https://archive.org/details/specimensofprint00mackrich/page/n56/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
- [Compact Book of Specimens, MacKellar, Smiths & Jordan, Philadelphia, 1892, archive n57, printed page 53](https://archive.org/details/specimensofprint00mackrich/page/n57/mode/1up) — United States publication of 1892. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00mackrich).
- [American Type Founders Company, Specimens of Type, 1896, part 15, printed page 274, PDF page 15](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-15-publicdomain.pdf#page=15) — United States public domain printing of 1896. The reference is a photograph of an original specimen page in the Garland facsimile. [Rights basis](https://www.circuitousroot.com/images/artifice/letters/press/noncomptype/typography/atf/atf-collective-specimen-garland-badscan/atf-1896-specimens-of-type-garland-1981-part-15-publicdomain.pdf).
- [American Type Founders Company, Specimens of Type, Borders, Ornaments, Brass Rules and Cuts, Brigham Young University copy, 1897, archive n547, printed page 545](https://archive.org/details/specimensoftypeb00amer/page/n547/mode/1up) — United States publication of 1897. Public domain by age. [Rights basis](https://archive.org/details/specimensoftypeb00amer).
- [American Type Founders Company, A Desk Book of Printing Types, 1898, archive n556, printed page 566](https://archive.org/details/deskbookofprinti00amer/page/n556/mode/1up) — United States publication of 1898. Public domain by age. [Rights basis](https://archive.org/details/deskbookofprinti00amer).
- [American Type Founders Company, Specimens of Printing Types, New York, camera image, 1897, archive n97, printed page 67](https://archive.org/details/specimensofprint00amerrich/page/n97/mode/1up) — United States publication of 1897. Public domain by age. [Rights basis](https://archive.org/details/specimensofprint00amerrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build mackellar-grolier-initials-1892
python scripts/fontrevival.py sizecheck mackellar-grolier-initials-1892
python scripts/fontrevival.py check mackellar-grolier-initials-1892
python scripts/fontrevival.py glyph mackellar-grolier-initials-1892 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
