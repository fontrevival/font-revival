"""Assemble the measured Italic Gothic curves into the CFF master for import."""
import argparse
import json
import math
from pathlib import Path

from fontTools.ttLib import TTFont

from trace_specimen import assemble


def prepare(family, output):
    source = family / "source"
    tracing = json.loads((source / "tracing.json").read_text())
    companions = json.loads((source / "companions.json").read_text())
    curves = json.loads((source / "italic-gothic.json").read_text())
    if set(curves) != set(tracing["glyphs"]):
        raise ValueError("Expected a source impression for each drawing")
    assemble(family, curves | companions["glyphs"], companions["aliases"], output,
             (source / "features.fea").read_text(), tracing["font_metrics"])

    design = json.loads((family / "font.json").read_text())["id"]
    run = {"mackellar-italic-gothic-condensed-no40-1876": 28,
           "mackellar-italic-gothic-no42-1876": 30}[design]
    angle = round(-math.degrees(math.atan(run / 100)), 3)
    with TTFont(output, recalcTimestamp=False) as font:
        font["hhea"].caretSlopeRise = 100
        font["hhea"].caretSlopeRun = run
        font["post"].italicAngle = angle
        font["CFF "].cff.topDictIndex[0].ItalicAngle = angle
        font.save(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    prepare(Path(__file__).resolve().parents[1], args.output)
