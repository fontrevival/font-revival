"""Assemble the measured Condensed Clarendon No. 40 curves into the CFF master for import."""
import argparse
import json
from pathlib import Path

from trace_specimen import assemble


def prepare(family, output):
    source = family / "source"
    tracing = json.loads((source / "tracing.json").read_text())
    companions = json.loads((source / "companions.json").read_text())
    curves = json.loads((source / "condensed-clarendon.json").read_text())
    small = {name: curves.pop(name) for name in tracing["small_capitals"]}
    if set(curves) != set(tracing["glyphs"]) or len(small) != 26:
        raise ValueError("Expected a source impression for each drawing")
    assemble(family, curves | companions["glyphs"], companions["aliases"], output,
             (source / "features.fea").read_text(), tracing["font_metrics"], extra_drawings=small)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    prepare(Path(__file__).resolve().parents[1], args.output)
