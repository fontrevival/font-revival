"""Rectify the four measured outside edges of the engraved 1892 zodiac diagram."""
from pathlib import Path
import json
from PIL import Image

def prepare(family):
    recipe=json.loads((family/'source/zodiac-man-1892.json').read_text())
    with Image.open(family/recipe['original_file']) as native:
        page=native.convert('L').transpose(Image.Transpose.ROTATE_270)
        rectified=page.transform(tuple(recipe['image_size']),Image.Transform.QUAD,
            tuple(recipe['quad_ul_ll_lr_ur']),Image.Resampling.BICUBIC,fillcolor=255)
        rectified.save(family/recipe['prepared_file'])

if __name__=='__main__':prepare(Path(__file__).resolve().parents[1])
