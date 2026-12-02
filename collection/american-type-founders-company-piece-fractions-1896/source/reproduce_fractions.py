"""Rebuild American Type Founders Company Piece Fractions from its source crops and measured rules."""
from argparse import ArgumentParser
import json
from pathlib import Path

from PIL import Image
from trace_specimen import assemble, glyph_name, require_potrace, trace


def read(path):
    return json.loads(path.read_text())


def prepare(family, output, potrace):
    require_potrace(potrace)
    source = family / "source"
    data = read(source / "tracing.json")
    companions = read(source / "companions.json")
    measure = read(source / "fraction-measurements.json")
    with Image.open(family / measure["selected_source_file"]) as raw:
        image = raw.convert("L")
    digits = {char: trace(image, recipe, potrace) for char, recipe in data["glyphs"].items()}
    alternates = {}
    for char, drawing in digits.items():
        name = glyph_name(char) + ".bar"
        bar = measure["glyphs"][name]["straightened_bar"]
        left, bottom, right, top = (bar[key] for key in ("left", "bottom", "right", "top"))
        path = f"M{left} {bottom}V{top}H{right}V{bottom}Z"
        alternates[name] = dict(path=drawing["path"] + path, advance_width=drawing["advance_width"])
    assemble(family, companions["glyphs"] | digits, companions["aliases"], output,
             (source / "features.fea").read_text(), data["font_metrics"], alternates)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--potrace", default="potrace")
    args = parser.parse_args()
    prepare(Path(__file__).resolve().parents[1], args.output, args.potrace)
