"""Reproduce the display logotypes from their original impressions."""
import argparse
import json
from pathlib import Path

from PIL import Image
from trace_specimen import assemble, require_potrace, trace


def register_transfer(images, entry):
    """Use the same cast from another impression at native scale."""
    source = images[entry["file"]]
    donor = entry.get("transfer")
    if not donor:
        return source
    combined = source.copy()
    for region in donor["regions"]:
        block = images[donor["file"]].crop(region["box"])
        combined.paste(block, tuple(region["target"]))
    return combined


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
    files={entry["file"] for group in ("glyphs","small_capitals","extra_glyphs") for entry in recipe[group].values()}
    files.update(e["transfer"]["file"] for e in recipe["glyphs"].values() if "transfer" in e)
    images={}
    for file in files:
        with Image.open(family/file) as native:
            images[file]=native.convert("L")
    regular={letter:trace(register_transfer(images,entry),entry,args.potrace) for letter,entry in recipe["glyphs"].items()}
    small={name:trace(images[entry["file"]],entry,args.potrace) for name,entry in recipe["small_capitals"].items()}
    regular.update(companions["glyphs"])
    small.update({name:trace(images[entry["file"]],entry,args.potrace) for name,entry in recipe["extra_glyphs"].items()})
    assemble(family,regular,companions["aliases"],args.output,
             (source/"features.fea").read_text(),recipe["font_metrics"],small)


if __name__=="__main__":
    main()
