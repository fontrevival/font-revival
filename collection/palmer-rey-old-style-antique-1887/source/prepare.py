"""Trace the measured upright crops and assemble Old Style Antique."""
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
    pages = {}
    text = {}
    for glyph, entry in book["glyphs"].items():
        name = entry["file"]
        if name not in pages:
            with Image.open(family / name) as page:
                pages[name] = page.convert("L")
        text[glyph] = draw(pages[name], entry, args.potrace)
    companions = json.loads((source / "companions.json").read_text())
    text.update(companions["glyphs"])
    assemble(family, text, companions["aliases"], args.output, (source / "features.fea").read_text(),
             book["font_metrics"], {})


if __name__ == "__main__":
    main()
