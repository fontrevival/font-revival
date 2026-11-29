"""Reproduce the CFF drawings and discretionary ligatures from recorded crops."""

import argparse
import json
from pathlib import Path

from PIL import Image

import fontrevival as fr
import trace_specimen as trace


def read(path):
    return json.loads(path.read_text())


def derive(family, output, potrace):
    trace.require_potrace(potrace)
    source = family / "source"
    recipe = read(source / "tracing.json")
    companions = read(source / "companions.json")
    images = {}
    proofs = {}
    for mark, entry in (recipe["glyphs"] | recipe["unencoded_glyphs"]).items():
        filename = entry["file"]
        if filename not in images:
            images[filename] = Image.open(family / filename).convert("L")
        proofs[mark] = trace.trace(images[filename], entry, potrace)
    drawings = {mark: data for mark, data in proofs.items() if len(mark) == 1}
    drawings.update(companions["glyphs"])
    extra = {mark: data for mark, data in proofs.items() if len(mark) > 1}
    trace.assemble(family, drawings, companions["aliases"], output,
                   (source / "features.fea").read_text(), recipe["font_metrics"], extra)
    fr.write_json(output.with_suffix(".paths.json"), drawings)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--family", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--potrace", default="potrace")
    args = parser.parse_args()
    derive(args.family, args.output, args.potrace)


if __name__ == "__main__":
    main()
