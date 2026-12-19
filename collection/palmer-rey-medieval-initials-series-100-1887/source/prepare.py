"""Reproduce the Medieval Initials from the native scans using the repository tracing tools."""
import argparse
import json
from pathlib import Path
from PIL import Image
from trace_specimen import assemble, require_potrace, trace, transform_traced_drawing


def prepare(family, output, potrace):
    require_potrace(potrace)
    src = family / "source"
    recipe = json.loads((src / "tracing.json").read_text())
    spaces = json.loads((src / "companions.json").read_text())
    images = {}

    def draw(entry):
        file = family / entry["file"]
        if file not in images:
            with Image.open(file) as image:
                images[file] = image.convert("L")
        outline = trace(images[file], entry, potrace)
        return transform_traced_drawing(outline, entry["post_trace_transform"])

    glyphs = {c: draw(entry) for c, entry in recipe["glyphs"].items()}
    glyphs.update(spaces["glyphs"])
    extras = {name: draw(entry) for name, entry in recipe["extra_glyphs"].items()}
    feature_file = src / "features.fea"
    features = feature_file.read_text() if feature_file.exists() else ""
    assemble(family, glyphs, spaces["aliases"], output, features, recipe["font_metrics"], extras)
    return glyphs, extras


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--potrace", default="potrace")
    args = parser.parse_args()
    prepare(Path(__file__).resolve().parents[1], args.output, args.potrace)
