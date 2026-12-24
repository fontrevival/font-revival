"""Assemble Centennial's ornamental alphabet from the editable outlines."""
import argparse
import json
from pathlib import Path

from trace_specimen import assemble


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--potrace', help=argparse.SUPPRESS)
    args = parser.parse_args()
    source = Path(__file__).resolve().parent
    spec = load(source / 'tracing.json')
    companion = load(source / 'companions.json')
    drawings = {ch: load(source / 'glyphs' / (ch + '.json'))
                for ch in spec['glyphs']}
    drawings.update(companion['glyphs'])
    assemble(source.parent, drawings, companion['aliases'], args.output,
             metrics=spec['font_metrics'])


if __name__ == '__main__':
    main()
