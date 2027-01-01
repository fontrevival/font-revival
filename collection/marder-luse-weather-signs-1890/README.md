# Marder Luse Weather Signs 1890

Newspaper weather signs with captions. A narrow red streamer marks the start of the forecast and a small round stop finishes the staff.

![Historical scan beside the vector revival](specimens/preview.png)

**8 icon(s) · Version 1.000 · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/MarderLuseWeatherSigns1890-Regular.otf) · [TTF](fonts/MarderLuseWeatherSigns1890-Regular.ttf) · [WOFF2](web/MarderLuseWeatherSigns1890-Regular.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)



## Use in HTML

[Download the web bundle (ZIP)](downloads/marder-luse-weather-signs-1890-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains SVGs, fonts, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
<img src="collection/marder-luse-weather-signs-1890/svg/marder-luse-1890-p420-signal-blue.svg"
     alt="Blue weather flag for rain or snow" height="96">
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
    width: 0.622070em;
    vertical-align: middle;
    color: #a5422c;
  }
</style>
<svg class="revival-cut" role="img" aria-label="Blue weather flag for rain or snow">
  <use href="collection/marder-luse-weather-signs-1890/web/icons.svg#marder-luse-1890-p420-signal-blue"></use>
</svg>
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.

```html
<link rel="stylesheet" href="collection/marder-luse-weather-signs-1890/web/icons.css">
<span class="fr-icon fr-marder-luse-1890-p420-signal-blue" aria-hidden="true"
      style="font-size:96px;color:#a5422c"></span>
<span>Blue weather flag for rain or snow</span>
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+E000 and is recommended from
92 px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

The fonts and editable font source data are available under your choice of the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) (`MIT OR OFL-1.1`), with no Reserved Font Names. See [font licensing](FONT-LICENSES.txt) for the scope and notices. Other original project files, including standalone artwork, code and documentation, use MIT.

## Evidence and editing

**Foundry:** Marder, Luse & Co., Chicago

**Designer:** Historical engravers uncredited

**Observed:** Series No. 1 carries a square flag with BLUE printed horizontally in reverse. Series No. 2 has five hanging signs, a streamer and a stop. The winter sign reads RAIN OR SNOW. The other blue flag reads RAIN.

**Interpreted or new:** The second series shares a straight two-part staff. The stems, hooks, lettering and folds are drawn on a common grid. The white lines inside the streamer and the dark flags continue the surviving hatch marks. Some lengths are approximate.

- [Price List and Printers’ Purchasing Guide Showing Specimens of Printing Type Manufactured by Marder, Luse & Co., Chicago, 1890. University of Michigan copy, HathiTrust page 420, printed page 412.](https://hdl.handle.net/2027/mdp.39015033790497?urlappend=%3Bseq=420) — Original 1890 Chicago printing in the public domain in the United States. [Rights basis](https://catalog.hathitrust.org/Record/000772993).

Copyright (c) 2026 Harold Lehmann. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build marder-luse-weather-signs-1890
python scripts/fontrevival.py sizecheck marder-luse-weather-signs-1890
python scripts/fontrevival.py check marder-luse-weather-signs-1890
python scripts/fontrevival.py glyph marder-luse-weather-signs-1890 uniE000
```

## Sprite files

The sprites span numbered SVG files in `web/`. Each icon’s manifest entry and gallery example names the file containing it. Keep all sprite files together when distributing the collection.
