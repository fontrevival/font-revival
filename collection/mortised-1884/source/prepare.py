"""Reproduce the directly observed Mortised capitals, figures and original alternate widths from the native crop records."""
import argparse
import json
from pathlib import Path

from PIL import Image
from trace_specimen import assemble, require_potrace, trace

Image.MAX_IMAGE_PIXELS = 200_000_000


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",required=True,type=Path)
    parser.add_argument("--potrace",default="potrace")
    args = parser.parse_args()
    require_potrace(args.potrace)
    family=Path(__file__).resolve().parents[1]
    source=family/"source"
    recipe=json.loads((source/"tracing.json").read_text())
    companions=json.loads((source/"companions.json").read_text())
    files={entry["file"] for group in ("glyphs","alternate_glyphs") for entry in recipe[group].values()}
    images={}
    for file in files:
        with Image.open(family/file) as native:
            images[file]=native.convert("L")
    regular={letter:trace(images[entry["file"]],entry,args.potrace) for letter,entry in recipe["glyphs"].items()}
    alternates={name:trace(images[entry["file"]],entry,args.potrace) for name,entry in recipe["alternate_glyphs"].items()}
    regular.update(companions["glyphs"])
    assemble(family,regular,companions["aliases"],args.output,
             (source/"features.fea").read_text(),recipe["font_metrics"],alternates)


if __name__=="__main__":
    main()
