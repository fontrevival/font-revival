"""Reproduce all forty historical outlines with the retained source crops."""
from argparse import ArgumentParser
from pathlib import Path
import json

from PIL import Image

from trace_specimen import assemble, glyph_name, require_potrace, trace


SUFFIX = {'31':'','32':'.heavy','33':'.oldstyle','34':'.heavy.oldstyle'}


def prepare(family, target, potrace):
    require_potrace(potrace)
    measurements = json.loads((family/'source/series-measurements.json').read_text())
    tracing = json.loads((family/'source/tracing.json').read_text())
    companions = json.loads((family/'source/companions.json').read_text())
    features = (family/'source/features.fea').read_text()
    drawings = companions['glyphs'].copy()
    alternate = {}
    images = {}
    for series, variant in measurements.items():
        for char, record in variant.items():
            recipe = record['recipe']
            path = family / recipe['file']
            if path not in images:
                with Image.open(path) as original:
                    images[path] = original.convert('L')
            drawing = trace(images[path], recipe, potrace)
            if series == '31':
                drawings[char] = drawing
            else:
                alternate[glyph_name(char) + SUFFIX[series]] = drawing
    assemble(family, drawings, companions['aliases'], target, features,
             tracing['font_metrics'], alternate)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--potrace', default='potrace')
    args = parser.parse_args()
    prepare(Path(__file__).resolve().parents[1], args.output, args.potrace)
