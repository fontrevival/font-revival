"""Expand the measured Condensed Geometric centerlines into joined outlines."""

import argparse
import json
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path
import pathops

import trace_specimen as trace


FAMILY = Path(__file__).resolve().parents[1]
VERTICAL_STROKE = 19
HORIZONTAL_STROKE = 15
SIDE_BEARING = 33


def outline(centerline, width):
    straightening_ratio = HORIZONTAL_STROKE / VERTICAL_STROKE
    drawing = pathops.Path()
    scale = ((width - VERTICAL_STROKE) / 100) * straightening_ratio
    offset = (SIDE_BEARING + VERTICAL_STROKE / 2) * straightening_ratio
    parse_path(centerline, TransformPen(drawing.getPen(), (scale, 0, 0, 1, offset, 0)))
    drawing.stroke(HORIZONTAL_STROKE, pathops.LineCap.SQUARE_CAP, pathops.LineJoin.MITER_JOIN, 4)
    drawing.convertConicsToQuads()
    cleaned = pathops.simplify(drawing, fix_winding=True, keep_starting_points=True)
    out = SVGPathPen(None)
    cleaned.draw(TransformPen(out, (1 / straightening_ratio, 0, 0, 1, 0, 0)))
    return {"path": out.getCommands(), "advance_width": width + SIDE_BEARING * 2}


def prepare(destination):
    tracing = json.loads((FAMILY / "source/tracing.json").read_text())
    companions = json.loads((FAMILY / "source/companions.json").read_text())
    encoded = {" ": {"path": "", "advance_width": tracing["font_metrics"]["space_width"]}}
    alternates = {}
    for key, record in companions["glyphs"].items():
        fitted = outline(record["centerline"], tracing["glyphs"][key]["width"])
        if key.endswith(".alt"):
            alternates[key] = fitted
        else:
            encoded[key] = fitted
    features = (FAMILY / "source/features.fea").read_text()
    trace.assemble(FAMILY, encoded, companions["aliases"], destination, features,
                   tracing["font_metrics"], alternates)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    prepare(parser.parse_args().output)
