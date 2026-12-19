"""Trace the measured upright crops and assemble Elzevir Italic."""
import argparse
import json
import math
from pathlib import Path

from fontTools.misc.transform import Transform
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.roundingPen import RoundingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image

from trace_specimen import assemble, clean_crop, require_potrace, trace_mask, trace_transform


def draw(image, entry, executable):
    raw = trace_mask(clean_crop(image, entry), entry, executable)
    aligned = RecordingPen()
    angle = math.radians(entry["deskew_degrees"])
    raw.replay(TransformPen(aligned, Transform().rotate(angle)))
    transform, advance = trace_transform(aligned, entry)
    path = SVGPathPen(None)
    aligned.replay(TransformPen(RoundingPen(path), transform))
    return {"path": path.getCommands(), "advance_width": advance}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--potrace", default="potrace")
    args = parser.parse_args()
    require_potrace(args.potrace)
    source = Path(__file__).resolve().parent
    book = json.loads((source / "tracing.json").read_text())
    family = source.parent
    with Image.open(family / book["glyphs"]["A"]["file"]) as page:
        image = page.convert("L")
    def trace_group(name):
        return {g: draw(image, entry, args.potrace) for g, entry in book[name].items()}
    text = trace_group("glyphs")
    text.update(json.loads((source / "companions.json").read_text())["glyphs"])
    assemble(family, text, {}, args.output, (source / "features.fea").read_text(),
             book["font_metrics"], trace_group("extra_glyphs"))


if __name__ == "__main__":
    main()
