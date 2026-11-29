"""Prepare the documented Gothic No. 10 CFF master and its historic alternates."""

import argparse
import json
from pathlib import Path

import trace_specimen as trace


FAMILY = Path(__file__).resolve().parents[1]


def traced(recipes, potrace):
    drawings = {}
    for name, entry in recipes.items():
        drawing = trace.prepare_entry((FAMILY / entry["file"], entry, [], None, None, potrace, name))
        drawings[name] = drawing["solid"]
    return drawings


def prepare(output, potrace):
    trace.require_potrace(potrace)
    recipe = json.loads((FAMILY / "source/tracing.json").read_text())
    companions = json.loads((FAMILY / "source/companions.json").read_text())
    if set(recipe["glyphs"]).intersection(companions["glyphs"]):
        raise ValueError("Historic drawings must retain their own trace.")
    drawings = traced(recipe["glyphs"], potrace) | companions["glyphs"]
    adjustments = json.loads((FAMILY / "source/outline-adjustments.json").read_text())
    for character, record in adjustments["glyphs"].items():
        if character not in recipe["glyphs"]:
            raise ValueError(f"Untraced outline adjustment for {character}.")
        drawings[character] = {"path": record["path"], "advance_width": record["advance_width"]}
    alternates = traced(recipe["alternates"], potrace)
    formatting = (FAMILY / "source/features.fea").read_text()
    trace.assemble(FAMILY, drawings, companions["aliases"], output, formatting,
                   recipe["font_metrics"], alternates)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--potrace", default="potrace")
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    prepare(args.output, args.potrace)
