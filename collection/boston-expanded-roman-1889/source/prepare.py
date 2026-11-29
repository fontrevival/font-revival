"""Fit cubic outlines to enlarged grayscale samples of the stock-table sorts."""
import argparse
import json
from pathlib import Path
import sys

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.roundingPen import RoundingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image

FAMILY = Path(__file__).resolve().parents[1]
ROOT = next(parent for parent in FAMILY.parents if (parent / "scripts/fontrevival.py").is_file())
sys.path.insert(0, str(ROOT / "scripts"))
from trace_specimen import assemble, clean_crop, require_potrace, trace_mask


def trace_crop(page, entry, enlargement, potrace):
    crop = page.crop(entry["box"])
    large = crop.resize((crop.width * enlargement, crop.height * enlargement),
                        Image.Resampling.BICUBIC)
    settings = entry | {
        "box": [0, 0, large.width, large.height],
        "paper_normalization_radius": entry["paper_normalization_radius"] * enlargement,
        "blur": entry["blur"] * enlargement,
    }
    if "component_min_area" in entry:
        settings["component_min_area"] = round(entry["component_min_area"] * enlargement ** 2)
    mask = clean_crop(large, settings)
    return trace_mask(mask, settings, potrace), mask


def drawing_from_crop(page, entry, enlargement, units_per_pixel, potrace):
    path, _ = trace_crop(page, entry, enlargement, potrace)
    bounds = BoundsPen(None)
    path.replay(bounds)
    x_min, y_min, x_max, _y_max = bounds.bounds
    scale = units_per_pixel / (10 * enlargement)
    left, right = entry["bearings"]
    matrix = (scale, 0, 0, scale, left - x_min * scale, entry["y_min"] - y_min * scale)
    pen = SVGPathPen(None)
    path.replay(TransformPen(RoundingPen(pen), matrix))
    return {
        "advance_width": round((x_max - x_min) * scale) + left + right,
        "path": pen.getCommands(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--potrace", default="potrace")
    args = parser.parse_args()
    require_potrace(args.potrace)
    recipe = json.loads((FAMILY / "source/tracing.json").read_text())
    companions = json.loads((FAMILY / "source/companions.json").read_text())
    images = {
        name: Image.open(FAMILY / name).convert("L")
        for name in {entry["file"] for entry in recipe["glyphs"].values()}
    }
    drawings = {
        text: drawing_from_crop(images[entry["file"]], entry, recipe["interpolation_scale"],
                                recipe["units_per_native_pixel"], args.potrace)
        for text, entry in recipe["glyphs"].items()
    } | companions["glyphs"]
    features = (FAMILY / "source/features.fea").read_text()
    assemble(FAMILY, drawings, companions["aliases"], args.output, features,
             recipe["font_metrics"])
    print(f"Prepared {len(drawings)} character drawings.")


if __name__ == "__main__":
    main()
