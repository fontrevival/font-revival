"""Regenerate four levelled 1896 Boston calendar witnesses from the original ruled cells."""
from pathlib import Path
import json
from PIL import Image
def prepare(family):
    register=json.loads((family/'reference/perpetual-1896.json').read_text())
    with Image.open(family/register['original_file']) as original:
        for cell in register['selected_cells']:
            crop=original.crop(cell['outer_box']).convert('L')
            crop=crop.rotate(cell['counterclockwise_degrees'],resample=Image.Resampling.BICUBIC,fillcolor=255)
            crop.save(family/cell['level_file'])
if __name__=='__main__':
    prepare(Path(__file__).resolve().parents[1])
