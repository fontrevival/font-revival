"""Compile the registered wide Geometric hairline into an OTF."""

import argparse
import json
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path
import pathops

import trace_specimen as trace


FAMILY = Path(__file__).resolve().parents[1]
VERTICAL_STROKE = 31
HORIZONTAL_STROKE = 30
SIDE_BEARING = 35


def outline(centerline, width):
    ratio = HORIZONTAL_STROKE / VERTICAL_STROKE
    drawing = pathops.Path()
    scale = ((width - VERTICAL_STROKE) / 100) * ratio
    offset = (SIDE_BEARING + VERTICAL_STROKE / 2) * ratio
    parse_path(centerline, TransformPen(drawing.getPen(), (scale, 0, 0, 1, offset, 0)))
    drawing.stroke(HORIZONTAL_STROKE, pathops.LineCap.SQUARE_CAP, pathops.LineJoin.MITER_JOIN, 4)
    drawing.convertConicsToQuads()
    cleaned = pathops.simplify(drawing, fix_winding=True, keep_starting_points=True)
    pen = SVGPathPen(None)
    cleaned.draw(TransformPen(pen, (1 / ratio, 0, 0, 1, 0, 0)))
    return {"path": pen.getCommands(), "advance_width": width + (SIDE_BEARING * 2)}


def prepare(destination):
    tracing = json.loads((FAMILY / "source/tracing.json").read_text())
    companions = json.loads((FAMILY / "source/companions.json").read_text())
    metrics = tracing["font_metrics"]
    glyphs = {" ": {"path": "", "advance_width": metrics["space_width"]}}
    glyphs.update({key: outline(record["centerline"], tracing["glyphs"][key]["width"])
                   for key, record in companions["glyphs"].items()})
    trace.assemble(FAMILY, glyphs, companions["aliases"], destination, metrics=metrics)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    prepare(parser.parse_args().output)
