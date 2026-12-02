"""Prepare the original American Type Founders Company special stock and cancelled figure outlines."""
from argparse import ArgumentParser
import json
from pathlib import Path

from PIL import Image
from trace_specimen import assemble, glyph_name, require_potrace, trace


def prepare(family, output, potrace):
    require_potrace(potrace)
    source=family/"source"
    parts=json.loads((source/"series-measurements.json").read_text())
    companions=json.loads((source/"companions.json").read_text())
    tracing=json.loads((source/"tracing.json").read_text())
    feature_file=source/"features.fea"
    features=feature_file.read_text() if feature_file.exists() else ""
    drawings=companions["glyphs"].copy()
    extras={}
    photos={}
    for suffix, members in parts.items():
        for ch, recipe in members.items():
            if ch == " ":
                outline=recipe
            else:
                image_path=family/recipe["file"]
                if image_path not in photos:
                    photos[image_path]=Image.open(image_path).convert("L")
                outline=trace(photos[image_path],recipe,potrace)
            if suffix:
                extras[glyph_name(ch)+"."+suffix]=outline
            else:
                drawings[ch]=outline
    assemble(family,drawings,companions["aliases"],output,features,tracing["font_metrics"],extras)


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--potrace",default="potrace")
    args=p.parse_args()
    prepare(Path(__file__).resolve().parents[1],args.output,args.potrace)
