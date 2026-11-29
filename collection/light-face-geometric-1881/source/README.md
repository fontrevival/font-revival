# Light Face Geometric source preparation

Central Type Foundry’s 1881 design patent D12,123 shows the full Geometric alphabets, figures, and marks. Boston’s 1889 heading on p. 156 reads `LIGHT-FACE GEOMETRICS.` The top of the page shows the wide face. The bottom includes its separate later Condensed companion. The Central and Boston 1892, Ryan 1894, and ATF Pacific 1896 settings document the wide face under the short name Geometric.

The native 300 dpi patent plate is preserved. `native-crops.json` traces every encoded ink impression back to its plate coordinates. `companions.json` records the fitted stroke centerlines using the relative horizontal position and a normalized 700-unit cap height. `tracing.json` preserves each measured ink width and native proof crop.

The 24-point 1892 Central and Boston upper H of `HANDSOMER` at archive leaf 51 gives both vertical press stems near 32 units. The top and base bars range from 29 to 32 units after normalization. The fitted design uses a 31-unit vertical and 30-unit horizontal stroke. The lower edge accents and punctuation follow the original alphabet. The press and patent both corroborate the angular connections specific to this cut, including S, s, and the two-stem dollar sign.

```sh
PYTHONPATH=scripts .venv/bin/python collection/light-face-geometric-1881/source/derive.py \
  --output /tmp/LightFaceGeometric1881-Regular.otf
```
