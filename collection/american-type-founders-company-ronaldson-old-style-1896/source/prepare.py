"""Prepare Ronaldson Old Style from the registered historical impressions."""
import argparse
import json
from fontTools.pens.boundsPen import BoundsPen
from fontTools.svgLib.path import parse_path
from pathlib import Path

from PIL import Image, ImageDraw
from trace_specimen import assemble, glyph_name, require_potrace, trace, transform_drawing


def trace_sort(image, entry, potrace):
    scale = entry.get("sampling", 1)
    native = image.crop(entry.get("mark_box", entry["box"]))
    for box in entry.get("erase", []):
        ImageDraw.Draw(native).rectangle(box, fill=255)
    im = native.resize((scale * native.width, scale * native.height), Image.Resampling.BICUBIC)
    if entry.get("deskew_ccw"):
        im = im.rotate(entry["deskew_ccw"], Image.Resampling.BICUBIC, expand=True, fillcolor=255)
    settings = dict(entry, box=[0, 0, *im.size], blur=entry["blur"] * scale, erase=[])
    return trace(im, settings, potrace)



def accented(image, entry, base, potrace):
    """Fit the mark from this impression above or below the same registered sort."""
    width = base["advance_width"]
    left = (width - entry["ink_width"]) // 2 + entry["offset"]
    settings = dict(entry, bearings=[left, width - left - entry["ink_width"]])
    mark = trace_sort(image, settings, potrace)
    path = base["path"]
    if entry["base"] == "i":
        # The accent replaces the dot. Keep only the stem and its serifs.
        parts = []
        for contour in path.split("M")[1:]:
            pen = BoundsPen(None)
            parse_path("M" + contour, pen)
            if pen.bounds[3] < 500:
                parts.append("M" + contour)
        if len(parts) != 1 or path.count("M") != 2:
            raise ValueError("Unexpected i contours.")
        path = parts[0]
    return {"path": path + mark["path"], "advance_width": width}



def prepare(family, output, potrace="potrace"):
    require_potrace(potrace)
    source = family / "source"
    recipe = json.loads((source / "tracing.json").read_text())
    companions = json.loads((source / "companions.json").read_text())
    groups = ("glyphs", "small_capitals", "ligatures")
    drawings = {}
    records = json.loads((family / "reference/source-record.json").read_text())
    pages = {item["file"] for item in records}
    for group in groups:
        for entry in recipe[group].values():
            if entry["file"] not in pages:
                raise ValueError("Missing reference " + entry["file"])

    # Complete both cases before fitting their accents. Keep a single native
    # scan in memory. Use the order of the stock lists for the resulting font.
    pen_drawings = json.loads((source / "fine-strokes.json").read_text())
    for with_mark in (False, True):
        for page in records:
            batch = [(char, spec) for group in groups for char, spec in recipe[group].items()
                     if spec["file"] == page["file"] and ("base" in spec) == with_mark]
            if not batch:
                continue
            with Image.open(family / page["file"]) as original:
                image = original.convert("L")
                for char, spec in batch:
                    if "pen_drawing" in spec:
                        drawings[char] = pen_drawings[spec["pen_drawing"]]
                    elif with_mark:
                        drawings[char] = accented(image, spec, drawings[spec["base"]], potrace)
                    else:
                        drawings[char] = trace_sort(image, spec, potrace)
                image.close()

    keys = list(recipe["glyphs"])
    position = recipe["space_index"]
    basic = {ch: drawings[ch] for ch in keys[:position]}
    basic.update(companions["glyphs"])
    basic.update({ch: drawings[ch] for ch in keys[position:]})
    features = {k: drawings[k] for group in groups[1:] for k in recipe[group]}

    # Page 52 shows the same minute cutting in two positions. The paired
    # pen drawings have a common baseline before the vertical translation.
    miniatures = json.loads((source / "superiors-and-inferiors.json").read_text())
    for tag, row in miniatures["positions"].items():
        for char, setting in row.items():
            model = miniatures["drawings"][char]
            name = glyph_name(char) + "." + tag
            features[name] = transform_drawing(model, (1, 0, 0, 1, 0, setting["baseline"]))

    assemble(family, basic, companions["aliases"], output,
             (source / "features.fea").read_text(), recipe["font_metrics"], features)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--potrace", default="potrace")
    args = parser.parse_args()
    prepare(Path(__file__).resolve().parents[1], args.output, args.potrace)
