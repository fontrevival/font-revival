"""Assemble MacKellar Old Style from measured impressions and fitted contours."""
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
    scale = entry.get("sampling", 1)
    if scale > 1:
        native = image.crop(entry["box"])
        image = native.resize((native.width * scale, native.height * scale),
                              Image.Resampling.BICUBIC)
        entry = dict(entry, box=[0, 0, *image.size], blur=entry["blur"] * scale)
    raw = trace_mask(clean_crop(image, entry), entry, executable)
    aligned = RecordingPen()
    angle = math.radians(entry["deskew_degrees"])
    raw.replay(TransformPen(aligned, Transform().rotate(angle)))
    transform, advance = trace_transform(aligned, entry)
    path = SVGPathPen(None)
    aligned.replay(TransformPen(RoundingPen(path), transform))
    return {"path": path.getCommands(), "advance_width": advance}


def prepare(family, output, potrace="potrace"):
    require_potrace(potrace)
    source = family / "source"
    book = json.loads((source / "tracing.json").read_text())
    companions = json.loads((source / "companions.json").read_text())
    fitted = json.loads((source / "fine-strokes.json").read_text())
    groups = ("glyphs", "small_capitals", "ligatures")
    letters = {}
    for ref in json.loads((family / "font.json").read_text())["sources"]:
        name = ref["file"]
        batch = [(g, entry) for group in groups for g, entry in book[group].items()
                 if entry["file"] == name]
        if not batch:
            continue
        with Image.open(family / name) as page:
            image = page.convert("L")
            for glyph, entry in batch:
                if entry.get("fitted"):
                    letters[glyph] = fitted[glyph]
                else:
                    letters[glyph] = draw(image, entry, potrace)
            image.close()
    # Retain the glyph indices of the original character set, including space.
    order = list(book["glyphs"])
    position = book["space_index"]
    text = {g: letters[g] for g in order[:position]}
    text.update(companions["glyphs"])
    text.update({g: letters[g] for g in order[position:]})
    extra = {g: letters[g] for group in groups[1:] for g in book[group]}
    assemble(family, text, companions["aliases"], output, (source / "features.fea").read_text(),
             book["font_metrics"], extra)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--potrace", default="potrace")
    args = parser.parse_args()
    prepare(Path(__file__).resolve().parents[1], args.output, args.potrace)
