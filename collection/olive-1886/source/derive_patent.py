"""Prepare the historical CFF master from the retained patent crops."""
import argparse
import json
from pathlib import Path

from trace_specimen import assemble, prepare_entry, require_potrace


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('output', type=Path)
    parser.add_argument('--potrace', default='potrace')
    args = parser.parse_args()
    family = Path(__file__).resolve().parents[1]
    data = json.loads((family / 'source/patent-tracing.json').read_text())
    require_potrace(args.potrace)
    drawings = {' ': {'path': '', 'advance_width': 260}}
    alternates = {}
    for name, recipe in data['recipes'].items():
        source = family / recipe['file']
        result = prepare_entry((source, recipe, [], None, None, args.potrace, name))['solid']
        if len(name) == 1:
            drawings[name] = result
        else:
            alternates[name] = result
    assemble(family, drawings, data['aliases'], args.output,
             features=data['features'], metrics=data['metrics'], extra_drawings=alternates)


if __name__ == '__main__':
    main()
