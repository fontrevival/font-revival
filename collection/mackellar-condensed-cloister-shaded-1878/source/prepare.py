"""Assemble the measured Condensed Cloister Shaded curves into the CFF master for import."""
import argparse
import json
from pathlib import Path

from trace_specimen import assemble


def prepare(family, output):
    source = family / "source"
    tracing = json.loads((source / "tracing.json").read_text())
    companions = json.loads((source / "companions.json").read_text())
    curves = json.loads((source / "cloister.json").read_text())
    if set(curves) != set(tracing["glyphs"]):
        raise ValueError("Expected a source impression for each drawing")
    # Retain the order of the first 40 glyphs, including the space.
    drawings = {ch: curves[ch] for ch in curves if ch not in ".,"}
    drawings.update(companions["glyphs"])
    drawings.update({ch: curves[ch] for ch in ".,"})
    assemble(family, drawings, companions["aliases"], output,
             (source / "features.fea").read_text(), tracing["font_metrics"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    prepare(Path(__file__).resolve().parents[1], args.output)
