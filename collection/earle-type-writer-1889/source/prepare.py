"""Prepare the CFF master by tracing and registering the documented impressions."""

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


def drawing_from_crop(page, entry, units_per_pixel, potrace):
    mask = clean_crop(page, entry)
    outline = trace_mask(mask, entry, potrace)
    # The shared mask includes a four-pixel white border and Potrace reports
    # y-up coordinates in tenths of a pixel. Keep both axes at one scale.
    width = entry["advance_width"]
    box_x, box_y = entry["box"][:2]
    x = (box_x - 4 - entry["center_of_advance_px"]) * units_per_pixel + width / 2
    y = (entry["baseline_px"] - (box_y - 4 + mask.height)) * units_per_pixel
    scale = units_per_pixel / 10
    bounds = BoundsPen(None)
    outline.replay(bounds)
    left, bottom, right, _ = bounds.bounds
    if "registered_bottom" in entry:
        y = entry["registered_bottom"] - bottom * scale
    if entry.get("center_ink"):
        x = (width - (left + right) * scale) / 2
    # Retain the measured registration wherever it clears the cell edges.
    # Tight horizontal specimens get a small translation, never a squeeze.
    margin = min(8, (width - (right - left) * scale) / 2)
    x = min(max(x, margin - left * scale), width - margin - right * scale)
    output = SVGPathPen(None)
    outline.replay(TransformPen(RoundingPen(output), (scale, 0, 0, scale, x, y)))
    return {"advance_width": width, "path": output.getCommands()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--potrace", default="potrace")
    args = parser.parse_args()
    require_potrace(args.potrace)
    recipe = json.loads((FAMILY / "source/tracing.json").read_text())
    companions = json.loads((FAMILY / "source/companions.json").read_text())
    scale = recipe["native_row_geometry"]["units_per_pixel"]
    pages = {
        name: Image.open(FAMILY / name).convert("L")
        for name in {entry["file"] for entry in (recipe["glyphs"] | recipe["alternates"]).values()}
    }
    forms = {
        label: drawing_from_crop(pages[entry["file"]], entry, scale, args.potrace)
        for label, entry in (recipe["glyphs"] | recipe["alternates"]).items()
    }
    drawings = {key: forms[key] for key in recipe["glyphs"]} | companions["glyphs"]
    alternates = {key: forms[key] for key in recipe["alternates"]}
    features = (FAMILY / "source/features.fea").read_text()
    assemble(FAMILY, drawings, companions["aliases"], args.output, features,
             recipe["font_metrics"], alternates)
    print(f"Prepared {len(drawings)} character drawings and {len(alternates)} named alternates.")


if __name__ == "__main__":
    main()
