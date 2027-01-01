"""Assemble Cincinnati English Roman from measured impressions and fitted contours."""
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

from trace_specimen import assemble, clean_crop, require_potrace, trace_mask, trace_transform, glyph_name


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
    groups = ("glyphs", "small_capitals", "extra_glyphs")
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
    # Keep all existing glyph indices. Add the new encoded marks after the
    # small capitals and ff, using their own glyph names for the cmap.
    order = list(book["glyphs"])
    position = book["space_index"]
    text = {g: letters[g] for g in order[:position]}
    text.update(companions["glyphs"])
    extra = {g: letters[g] for g in book["small_capitals"]}
    extra["f_f"] = letters["f_f"]
    extra.update({glyph_name(g): letters[g] for g in order[position:]})
    extra.update({g: letters[g] for g in book["extra_glyphs"] if g != "f_f"})
    aliases = {g: g for g in order[position:]}
    aliases.update(companions["aliases"])
    assemble(family, text, aliases, output, (source / "features.fea").read_text(),
             book["font_metrics"], extra)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--potrace", default="potrace")
    args = parser.parse_args()
    prepare(Path(__file__).resolve().parents[1], args.output, args.potrace)
