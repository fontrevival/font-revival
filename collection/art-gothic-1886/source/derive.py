"""Trace documented Art Gothic sorts and compile their historical variants."""

import argparse
import json
from pathlib import Path

import trace_specimen as trace


FAMILY = Path(__file__).resolve().parents[1]


def prepare(output, potrace):
    trace.require_potrace(potrace)
    recipes = json.loads((FAMILY / "source/tracing.json").read_text())
    refinements = json.loads((FAMILY / "source/companions.json").read_text())
    outlines = {}
    for name, entry in recipes["glyphs"].items():
        result = trace.prepare_entry((FAMILY / entry["file"], entry, [], None, None, potrace, name))
        outlines[name] = result["solid"]
    for name, entry in refinements["glyphs"].items():
        outlines[name]["path"] = entry["path"]
    encoded = {" ": {"advance_width": recipes["font_metrics"]["space_width"], "path": ""}}
    unencoded = {}
    for name, drawing in outlines.items():
        if name.endswith(".alt"):
            unencoded[trace.glyph_name(name[0]) + ".alt"] = drawing
        else:
            encoded[name] = drawing
    features = (FAMILY / "source/features.fea").read_text()
    trace.assemble(FAMILY, encoded, refinements["aliases"], output, features,
                   recipes["font_metrics"], unencoded)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--potrace", default="potrace")
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    prepare(args.output, args.potrace)
