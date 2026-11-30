"""Prepare glyph overrides from the retained Pony source."""
import argparse
import json
from pathlib import Path

from PIL import Image
from trace_specimen import require_potrace, trace

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--potrace', default='potrace')
args = parser.parse_args()
require_potrace(args.potrace)
family = Path(__file__).resolve().parents[1]
recipes = json.loads((family / 'source/pony-letter-crops.json').read_text())['glyphs']
out = family / 'source/glyphs'
out.mkdir(exist_ok=True)
for char, cfg in recipes.items():
    with Image.open(family / cfg['file']) as raster:
        drawing = trace(raster.convert('L'), cfg, args.potrace)
    drawing.update(glyph=char, notes='Directly traced from the 72-point Pony Latin Condensed, printed p. 153. The existing advance, bounds and baseline set the dimensions.')
    (out / f'{char}.json').write_text(json.dumps(drawing, indent=2) + '\n')
