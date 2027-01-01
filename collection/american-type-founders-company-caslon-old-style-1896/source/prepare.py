"""Prepare Caslon Old Style from the original pages and the family tracing records."""
import argparse
import json
from pathlib import Path

from PIL import Image

from trace_specimen import assemble, require_potrace, trace


def trace_sort(image, entry, potrace):
    scale = entry.get("sampling", 1)
    if scale == 1:
        return trace(image, entry, potrace)
    # Interpolate the original grey levels before applying the ink threshold.
    # This allows curved edges to fall between the original scan pixels.
    native = image.crop(entry["box"])
    scaled = native.resize((scale * native.width, scale * native.height), Image.Resampling.BICUBIC)
    settings = dict(entry, box=[0, 0, *scaled.size], blur=entry["blur"] * scale)
    if "erase" in entry:
        settings["erase"] = [
            [l * scale, t * scale, (r + 1) * scale - 1, (b + 1) * scale - 1]
            for l, t, r, b in entry["erase"]
        ]
    return trace(scaled, settings, potrace)


def prepare(family, output, potrace="potrace"):
    require_potrace(potrace)
    source = family / "source"
    recipe = json.loads((source / "tracing.json").read_text())
    companions = json.loads((source / "companions.json").read_text())
    regular, features = {}, {}
    # Keep only one full resolution scan open at a time.
    groups = (("glyphs", regular), ("small_capitals", features), ("ligatures", features))
    for ref in json.loads((family / "reference/source-record.json").read_text()):
        file = ref["file"]
        with Image.open(family / file) as native:
            image = native.convert("L")
            for group, target in groups:
                for letter, entry in recipe[group].items():
                    if entry["file"] == file:
                        target[letter] = trace_sort(image, entry, potrace)
            image.close()
    if len(regular) + len(features) != sum(len(recipe[group]) for group, _ in groups):
        raise ValueError("Missing source or duplicate glyph in Caslon recipe.")
    # Preserve the glyph order of the original alphabet and its space.
    ordered = {key: regular[key] for key in recipe["glyphs"]}
    position = recipe["space_index"]
    keys = list(ordered)
    regular = {key: ordered[key] for key in keys[:position]}
    regular.update(companions["glyphs"])
    regular.update({key: ordered[key] for key in keys[position:]})
    assemble(family, regular, companions["aliases"], output,
             (source / "features.fea").read_text(), recipe["font_metrics"], features)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--potrace", default="potrace")
    args = parser.parse_args()
    prepare(Path(__file__).resolve().parents[1], args.output, args.potrace)
