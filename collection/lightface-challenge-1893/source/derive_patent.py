"""Rebuild the Lightface Challenge CFF master from its registered original sorts."""

import argparse
import json
from pathlib import Path

from fontTools.ttLib import TTFont

from trace_specimen import assemble, prepare_entry, require_potrace


def derive(family, output, potrace):
    data=json.loads((family/"source/patent-tracing.json").read_text())
    require_potrace(potrace)
    drawings={" ":{"path":"","advance_width":270}}
    for character,entry in data["recipes"].items():
        drawings[character]=prepare_entry((family/entry["file"],entry,[],None,None,potrace,character))["solid"]
    assemble(family,drawings,data["aliases"],output,metrics=data["metrics"])
    with TTFont(output,recalcTimestamp=False) as font:
        font["post"].italicAngle = data["italic_angle"]
        font["CFF "].cff.topDictIndex[0].ItalicAngle = data["italic_angle"]
        font.save(output)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    parser.add_argument("--potrace",default="potrace")
    args=parser.parse_args()
    derive(Path(__file__).resolve().parents[1],args.output,args.potrace)
