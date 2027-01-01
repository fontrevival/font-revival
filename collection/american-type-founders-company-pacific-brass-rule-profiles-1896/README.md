# American Type Founders Company Pacific Brass Rule Profiles 1896

Four graduated, laminated and patterned brass rules from the Pacific Coast Blue Book.

![Historical scan beside the vector revival](specimens/preview.png)

**4 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/AmericanTypeFoundersCompanyPacificBrassRuleProfiles1896-Regular.otf) · [TTF](fonts/AmericanTypeFoundersCompanyPacificBrassRuleProfiles1896-Regular.ttf) · [WOFF2](web/AmericanTypeFoundersCompanyPacificBrassRuleProfiles1896-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/american-type-founders-company-pacific-brass-rule-profiles-1896-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/american-type-founders-company-pacific-brass-rule-profiles-1896/svg/american-type-founders-company-pacific-1896-p139-rule-14.svg"
     alt="Graduated shade rule with a detached lower hairline" height="96">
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
    width: 1.522000em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Graduated shade rule with a detached lower hairline">
  <use href="collection/american-type-founders-company-pacific-brass-rule-profiles-1896/web/icons.svg#american-type-founders-company-pacific-1896-p139-rule-14"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/american-type-founders-company-pacific-brass-rule-profiles-1896/web/icons.css">
<span class="fr-icon fr-american-type-founders-company-pacific-1896-p139-rule-14" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Graduated shade rule with a detached lower hairline</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
160 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** American Type Founders Company, San Francisco

**Designer:** Historical makers uncredited

**Observed:** The catalogue illustrates the straight profiles in several point bodies. No. 147 pairs a wide rounded scallop with a smaller tooth beneath an independent hairline.

**Interpreted or new:** Straight rails are squared to their measured cross sections. The patterned cut retains two complete engraved repeats.

- [Pacific Coast Blue Book, Brass Rules, printed p. 139](https://archive.org/details/pacificcoastblue00amerrich/page/n143/mode/1up) — Original United States printing published in 1896, public domain. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).
- [Pacific Coast Blue Book, Brass Rules, printed p. 140](https://archive.org/details/pacificcoastblue00amerrich/page/n144/mode/1up) — Original United States printing published in 1896, public domain. [Rights basis](https://archive.org/details/pacificcoastblue00amerrich).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build american-type-founders-company-pacific-brass-rule-profiles-1896
python scripts/fontrevival.py sizecheck american-type-founders-company-pacific-brass-rule-profiles-1896
python scripts/fontrevival.py check american-type-founders-company-pacific-brass-rule-profiles-1896
python scripts/fontrevival.py glyph american-type-founders-company-pacific-brass-rule-profiles-1896 uniE000
```
