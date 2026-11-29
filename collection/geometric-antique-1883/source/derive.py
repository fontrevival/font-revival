"""Trace Geometric Antique and square the straight edges of its metal model."""

import argparse
import json
import math
from pathlib import Path

from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.svgLib.path import parse_path

import trace_specimen as trace


FAMILY = Path(__file__).resolve().parents[1]


def point_segment_distance(point, start, end):
    dx = end[0] - start[0]
    dy = end[1] - start[1]
    size = dx * dx + dy * dy
    if not size:
        return math.dist(point, start)
    delta = (point[0] - start[0], point[1] - start[1])
    projection = (dx * delta[0] + dy * delta[1]) / size
    if not 0 <= projection <= 1:
        return min(math.dist(point, start), math.dist(point, end))
    return math.dist(delta, (projection * dx, projection * dy))


def simplify(points, tolerance=3):
    out = points.copy()
    while len(out) > 3:
        distances = [point_segment_distance(point, out[i - 1], out[(i + 1) % len(out)])
                     for i, point in enumerate(out)]
        best = min(range(len(out)), key=distances.__getitem__)
        if distances[best] > tolerance:
            break
        del out[best]
    return out


def square(points):
    points = simplify(points)
    proposed = [{} for _ in points]
    for i, start in enumerate(points):
        next_index = (i + 1) % len(points)
        end = points[next_index]
        dx, dy = [abs(a - b) for a, b in zip(end, start)]
        axis = None
        if dy >= 42 and dx <= min(19, dy * .065):
            axis = 0
        if dx >= 42 and dy <= min(19, dx * .065):
            axis = 1
        if axis is not None:
            value = round((start[axis] + end[axis]) / 2)
            proposed[i][axis] = value
            proposed[next_index][axis] = value
    return [tuple(values.get(axis, previous) for axis, previous in enumerate(point))
            for point, values in zip(points, proposed, strict=True)]


def clean_drawing(drawing):
    inp = RecordingPen()
    parse_path(drawing["path"], inp)
    out = SVGPathPen(None)
    points = []
    for op, operands in inp.value:
        if op in {"moveTo", "lineTo"}:
            points.append(operands[0])
        elif op in {"closePath", "endPath"}:
            if points[0] == points[-1]:
                points.pop()
            if len(points) >= 3:
                fitted = square(points)
                out.moveTo(fitted[0])
                for point in fitted[1:]:
                    out.lineTo(point)
                out.closePath()
            points = []
        else:
            raise ValueError("The square fit requires straight traced contours.")
    return dict(drawing, path=out.getCommands())


def prepare(output, potrace):
    trace.require_potrace(potrace)
    manifest = json.loads((FAMILY / "source/tracing.json").read_text())
    companions = json.loads((FAMILY / "source/companions.json").read_text())
    glyphs = {}
    for name, entry in manifest["glyphs"].items():
        polygon_recipe = dict(entry, alphamax=0)
        trace_result = trace.prepare_entry((FAMILY / entry["file"], polygon_recipe, [], None, None, potrace, name))
        glyphs[name] = clean_drawing(trace_result["solid"])
    glyphs.update(companions["glyphs"])
    features = (FAMILY / "source/features.fea").read_text() if (FAMILY / "source/features.fea").is_file() else ""
    trace.assemble(FAMILY, glyphs, companions["aliases"], output, features, manifest["font_metrics"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--potrace", default="potrace")
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    prepare(args.output, args.potrace)
