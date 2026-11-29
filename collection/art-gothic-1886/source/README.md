# Art Gothic source preparation

The first known press witness in this project is the Central Type Foundry showing in *The Inland Printer* for April 1886, p. 410. Boston lists the same design on p. 188 of its 1889 specimen. Palmer and Rey’s 1892 p. 224 supplies clear impressions of J, U, Y, and a large g. The 1896 and 1898 American Type Founders copies have matching forms and supply additional settings. The 1887 design patent D17,350 is the source for the full alphabet and the original alternative cuts.

`rows.json` identifies the chosen physical settings and their native page coordinates. `native-crops.json` records the original file, pixel rectangle, measured baseline, and cap-height reference for each isolated sort. For press settings, overlapping letters were isolated by ink component. For the patent, the extraction records the correction radius and the adjacent impression removed from j. `reference/sorts` contains the isolated trace inputs.

`tracing.json` normalizes these crops to a single scalable design and retains the descending oldstyle figures. `companions.json` records Bézier fits for damaged plate edges. The fits use the registered measured shapes and preserve the plate’s unusual letter structures. `features.fea` gives direct access to the separately engraved alternates with `ss01`.

The font preserves William E. Loy’s attribution of the cutting to Gustave F. Schroeder. James A. St. John identified the earlier commercial lettering. Carl Schraubstadter is named on the patent. The historical body sizes identify the source impressions.

Run the source recipe with the project’s Python environment and Potrace 1.16 from the collection root.

```sh
PYTHONPATH=scripts .venv/bin/python collection/art-gothic-1886/source/derive.py \
  --output /tmp/ArtGothic1886-Regular.otf
```
