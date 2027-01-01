"""Recover the printed contours and assemble the two cases and small capitals."""
import argparse
import json
import math
from pathlib import Path

from fontTools.misc.transform import Transform
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.roundingPen import RoundingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image, ImageDraw, ImageFilter

from trace_specimen import assemble, clean_crop, require_potrace, trace_mask, trace_transform


def draw(image, entry, executable):
    scale = entry.get("sampling", 1)
    native = image.crop(entry["box"])
    if entry.get("rotation"):
        native = native.rotate(entry["rotation"], expand=True)
    image = native.resize((native.width * scale, native.height * scale),
                          Image.Resampling.BICUBIC)
    for x, y, right, bottom in entry.get("erase", []):
        ImageDraw.Draw(image).rectangle(
            (x * scale, y * scale, right * scale - 1, bottom * scale - 1), fill=255)
    if entry.get("focus"):
        image = image.filter(ImageFilter.UnsharpMask(
            radius=1.42 * scale, percent=entry["focus"], threshold=2))
    entry = dict(entry, box=[0, 0, *image.size], rotation=0, blur=entry["blur"] * scale)
    entry.pop("erase", None)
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
    letters, alternates = {}, {}
    groups = [("glyphs", letters), ("small_capitals", alternates), ("ligatures", alternates)]
    for ref in json.loads((family / "font.json").read_text())["sources"]:
        name = ref["file"]
        with Image.open(family / name) as page:
            image = page.convert("L")
            for group, target in groups:
                for glyph, entry in book[group].items():
                    if entry["file"] == name:
                        target[glyph] = draw(image, entry, potrace)
            image.close()
    text = {glyph: letters[glyph] for glyph in book["glyphs"]}
    text.update(companions["glyphs"])
    extra = {g: alternates[g] for group in ("small_capitals", "ligatures") for g in book[group]}
    assemble(family, text, companions["aliases"], output, (source / "features.fea").read_text(),
             book["font_metrics"], extra)

    # Keep the original small-cap indices when extending the character map.
    from fontTools.ttLib import TTFont
    from fontTools.ttLib.reorderGlyphs import reorderGlyphs

    with TTFont(output, recalcTimestamp=False) as font:
        added = ["comma", "semicolon", "hyphen", "ae", "question", "quoteright"]
        reorderGlyphs(font, [g for g in font.getGlyphOrder() if g not in added] + added)
        font.save(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--potrace", default="potrace")
    args = parser.parse_args()
    prepare(Path(__file__).resolve().parents[1], args.output, args.potrace)
