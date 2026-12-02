"""Reproduce the original white-on-black figures from native negative witnesses."""
from argparse import ArgumentParser
import json
from pathlib import Path

from PIL import Image, ImageOps
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.reverseContourPen import ReverseContourPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.svgLib.path import parse_path
from trace_specimen import assemble, trace, require_potrace


def negative_cell(outline, y0, y1):
    path = outline["path"]
    sign = AreaPen()
    parse_path(path, sign)
    if sign.value > 0:
        rev = SVGPathPen(None)
        parse_path(path, ReverseContourPen(rev))
        path = rev.getCommands()
    advance = outline["advance_width"]
    cell = f"M-4 {y0}H{advance+4}V{y1}H-4Z"
    return {"path": cell + path, "advance_width": advance}


def prepare(family, output, potrace):
    require_potrace(potrace)
    source=family/"source"
    tracing=json.loads((source/"tracing.json").read_text())
    companions=json.loads((source/"companions.json").read_text())
    example=next(iter(tracing["glyphs"].values()))
    image=ImageOps.invert(Image.open(family/example["file"]).convert("L"))
    drawings=companions["glyphs"].copy()
    cell_min,cell_max=tracing["cell_y"]
    for ch,entry in tracing["glyphs"].items():
        drawings[ch]=negative_cell(trace(image,entry,potrace),cell_min,cell_max)
    assemble(family,drawings,companions["aliases"],output,metrics=tracing["font_metrics"])


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--potrace",default="potrace")
    args=p.parse_args()
    prepare(Path(__file__).resolve().parents[1],args.output,args.potrace)
