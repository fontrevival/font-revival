"""Assemble the measured MacKellar Gothic Condensed No. 44 curves into the CFF master for import."""
import argparse
import json
from pathlib import Path

from trace_specimen import assemble


def prepare(family, output):
    source = family / "source"
    tracing = json.loads((source / "tracing.json").read_text())
    companions = json.loads((source / "companions.json").read_text())
    curves = json.loads((source / "condensed.json").read_text())
    if set(curves) != set(tracing["glyphs"]):
        raise ValueError("Expected a source impression for each drawing")
    # Keep the space in its original position before the two later drawings.
    earlier = {c: data for c, data in curves.items() if c not in "&ﬁ"}
    drawings = earlier | companions["glyphs"] | curves
    assemble(family, drawings, companions["aliases"], output,
             (source / "features.fea").read_text(), tracing["font_metrics"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    prepare(Path(__file__).resolve().parents[1], args.output)
