"""Reproduce the grayscale dash impressions from the original plates and measured geometry."""
import hashlib
import json
from functools import lru_cache
from pathlib import Path

from PIL import Image


@lru_cache(maxsize=2)
def page(path, reading_rotation):
    with Image.open(path) as source:
        gray = source.convert('L')
    return gray.rotate(reading_rotation, expand=True) if reading_rotation else gray


def aligned(family, spec):
    gray = page(family / spec['file'], spec['reading_rotation']).crop(spec['native_box'])
    return gray.rotate(spec['angle'], resample=Image.Resampling.BICUBIC, expand=True,
                       fillcolor=spec['paper_fill'])


def reproduce(family):
    inventory = json.loads((family/'source/registered-stock.json').read_text())
    for item in inventory['stocks']:
        if 'alignment' not in item:
            continue
        spec = item['alignment']
        cut = aligned(family, spec).crop(spec['aligned_box'])
        digest = hashlib.sha256(cut.tobytes()).hexdigest()
        if digest != spec['pixels_sha256']:
            raise ValueError(f"Unexpected native pixels for stock {item['number']}")
        with Image.open(family/spec['crop']) as stored:
            if cut.size != stored.size or cut.tobytes() != stored.convert('L').tobytes():
                raise ValueError(f"Stored crop differs for stock {item['number']}")


if __name__ == '__main__':
    reproduce(Path(__file__).resolve().parents[1])
