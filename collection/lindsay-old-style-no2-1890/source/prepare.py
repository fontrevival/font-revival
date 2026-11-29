"""Prepare Old Style No. 2 with thresholds that preserve its pale hairlines."""
import argparse
import json
from pathlib import Path

from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.roundingPen import RoundingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image, ImageDraw, ImageFilter, ImageOps

from trace_specimen import assemble, components, require_potrace, trace_mask, trace_transform
from round_outline import smooth_rounds


def ink_mask(image, entry):
    crop = image.crop(entry["box"])
    # Interpolate the archived tonal transition for subpixel tracing. A narrow
    # minimum filter makes the screen follow the ink strength of each stroke.
    sample = crop.resize((3 * crop.width, 3 * crop.height), Image.Resampling.LANCZOS)
    paper = sorted(crop.get_flattened_data())[int(crop.width * crop.height * .85)]
    local_dark = sample.filter(ImageFilter.MinFilter(9))
    raw = sample.get_flattened_data()
    dark = local_dark.get_flattened_data()
    fraction = entry.get("contrast_fraction", .57)
    limit = entry.get("contrast_limit", 214)
    levels = [round(min(limit, max(150, value + fraction * (paper - value)))) for value in dark]
    thresholds = Image.frombytes("L", sample.size, bytes(levels))
    draw = ImageDraw.Draw(thresholds)
    for region in entry.get("pale_stroke_regions", []):
        draw.polygon([(round(x * sample.width), round(y * sample.height))
                      for x, y in region["points"]], fill=region["threshold"])
    mask = Image.frombytes("L", sample.size, bytes(
        0 if value < level and value + 5 < paper else 255
        for value, level in zip(raw, thresholds.get_flattened_data())
    ))
    mask = mask.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))
    mask = ImageOps.expand(mask, border=4, fill=255)
    regions = sorted(components(mask, 0), key=len, reverse=True)
    clean = Image.new("L", mask.size, 255)
    for region in regions[:entry.get("keep_components", 1)]:
        for point in region:
            clean.putpixel(point, 0)
    for region in components(clean, 255):
        if len(region) <= entry.get("fill_holes", 1) * 9:
            for point in region:
                clean.putpixel(point, 0)
    return clean.filter(ImageFilter.GaussianBlur(entry["smooth_spread"])).point(
        lambda value: 0 if value < 154 else 255)


def direct_traces(images, entries, potrace):
    drawings = {}
    for name, entry in entries.items():
        recipe = entry | {"alphamax": entry["alpha_fit"]}
        mask = ink_mask(images[entry["file"]], recipe)
        shape = trace_mask(mask, recipe, potrace)
        transform, advance = trace_transform(shape, recipe)
        pen = SVGPathPen(None)
        if entry.get("round_outline"):
            measured = RecordingPen()
            shape.replay(TransformPen(measured, transform))
            smooth_rounds(measured, RoundingPen(pen))
        else:
            shape.replay(TransformPen(RoundingPen(pen), transform))
        drawings[name] = {"path": pen.getCommands(), "advance_width": advance}
    return drawings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--potrace", default="potrace")
    args = parser.parse_args()
    require_potrace(args.potrace)
    family = Path(__file__).resolve().parents[1]
    source = family / "source"
    recipe = json.loads((source / "tracing.json").read_text())
    companions = json.loads((source / "companions.json").read_text())
    native_files = {entry["file"] for group in ("glyphs", "small_capitals")
                    for entry in recipe[group].values()}
    images = {}
    for file in native_files:
        with Image.open(family / file) as reference:
            images[file] = reference.convert("L")
    regular = direct_traces(images, recipe["glyphs"], args.potrace) | companions["glyphs"]
    small_capitals = direct_traces(images, recipe["small_capitals"], args.potrace)
    assemble(family, regular, companions["aliases"], args.output,
             (source / "features.fea").read_text(), recipe["font_metrics"], small_capitals)


if __name__ == "__main__":
    main()
