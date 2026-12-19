"""Expand the measured pen centres to a Geometric Italic master."""
import argparse
import json
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.roundingPen import RoundingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.svgLib.path import parse_path
import pathops

from trace_specimen import assemble


def outline(lines, figure=False):
    """Unite mitred strokes before applying the slope to the whole letter."""
    left, right, *strokes = lines
    path = pathops.Path()
    for coords in strokes:
        points = list(zip(coords[::2], coords[1::2], strict=True))
        # Square ends on orthogonal bars, flush cuts at diagonal joins.
        for index, other in ((0, 1), (-1, -2)):
            if points[0] == points[-1]:
                break
            x, y = points[index]
            dx, dy = x - points[other][0], y - points[other][1]
            if not dx or not dy:
                points[index] = (x + 10 * ((dx > 0) - (dx < 0)),
                                 y + 10 * ((dy > 0) - (dy < 0)))
        path.moveTo(*points[0])
        closed = points[0] == points[-1]
        for point in points[1:-1] if closed else points[1:]:
            path.lineTo(*point)
        if closed:
            path.close()
    path.stroke(20, pathops.LineCap.BUTT_CAP, pathops.LineJoin.MITER_JOIN, 3)
    path = pathops.simplify(path, clockwise=False)
    x0, _, x1, _ = path.bounds
    if figure:
        width = 582
        shift = (width - x1 - x0) / 2
    else:
        width = round(x1 - x0 + left + right)
        shift = left - x0
    pen = SVGPathPen(None)
    path.transform(1, 0, 0.24, 1, shift, 0).draw(RoundingPen(pen))
    return {"path": pen.getCommands(), "advance_width": width}


def bounds(data):
    pen = BoundsPen(None)
    parse_path(data["path"], pen)
    return tuple(map(round, pen.bounds))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    source = Path(__file__).resolve().parent
    plan = json.loads((source / "tracing.json").read_text())
    saved = json.loads((source / "companions.json").read_text())["glyphs"]
    drawings = {key: outline(entry["centres"], key.isdigit())
                for key, entry in plan["glyphs"].items()}
    drawings[" "] = saved[" "]
    if drawings != saved:
        raise ValueError("The expanded paths differ from the reviewed drawings.")
    fi = outline(plan["extra_glyphs"]["f_i"]["centres"])
    assemble(source.parent, drawings, {}, args.output,
             (source / "features.fea").read_text(), plan["font_metrics"], {"f_i": fi})


if __name__ == "__main__":
    main()
