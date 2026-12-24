"""Assemble the measured decimal drawings for import into Font Revival."""
import json
from argparse import ArgumentParser
from pathlib import Path

from trace_specimen import assemble


def prepare(family, output):
    source = family / "source"
    data = json.loads((source / "companions.json").read_text())
    metrics = json.loads((source / "tracing.json").read_text())["font_metrics"]
    features = source / "features.fea"
    assemble(family, data["glyphs"], data["aliases"], output,
             features.read_text() if features.exists() else "", metrics, data["extra_glyphs"])


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    prepare(Path(__file__).resolve().parents[1], parser.parse_args().output)
