"""Reproduce the wood repeats from the observed print and its measured join."""

import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image

import fontrevival as fr
import trace_specimen as trace


def read(path):
    return json.loads(path.read_text())


def square_tile(crop, threshold):
    ink = np.asarray(crop.convert("L")) < threshold
    # Small variations in ink spread along a rail must not repeat as teeth
    # at each join. Make detached rules constant within their observed band.
    active = ink.sum(axis=1) >= max(2,round(.08*ink.shape[1]))
    transitions = np.flatnonzero(np.diff(np.r_[False,active,False]))
    for start,stop in zip(transitions[::2],transitions[1::2],strict=True):
        interval = ink[start:stop]
        if stop-start <= 12 and interval.mean() >= .80:
            rails = np.flatnonzero(interval.mean(axis=1) >= .72)
            interval[:]=False
            interval[rails.min():rails.max()+1]=True
    # Both phases leave the same observed silhouette at the join. Resolve
    # single pixel impressions using the first and last two native columns.
    edges=np.stack((ink[:,0],ink[:,1],ink[:,-2],ink[:,-1]),axis=1)
    join=edges.sum(axis=1) >= 2
    ink[:,0]=ink[:,-1]=join
    return Image.fromarray(np.uint8(~ink)*255)


def square_plain_rails(crop, threshold, expected):
    ink = np.asarray(crop.convert("L")) < threshold
    active = ink.mean(axis=1) >= .75
    transitions = np.flatnonzero(np.diff(np.r_[False, active, False]))
    if len(transitions) != 2 * expected:
        raise ValueError(f"Expected {expected} separate horizontal rails.")
    return Image.fromarray(np.uint8(np.broadcast_to(~active[:, None], ink.shape)) * 255)


def derive(family, output, potrace):
    trace.require_potrace(potrace)
    source=family/"source"
    recipe=read(source/"tracing.json")
    companions=read(source/"companions.json")
    drawings, images = {},{}
    for ch,entry in recipe["glyphs"].items():
        file=entry["file"]
        if file not in images:
            with Image.open(family/file) as image:
                images[file]=image.convert("L")
        # Palmer & Rey repeats have an individually measured quadrilateral
        # and detached outer rules already defined in the tracing record.
        if "frame_corners" in entry:
            trace_data = trace.trace(images[file], entry, potrace)
            if "post_trace_transform" in entry:
                trace_data = trace.transform_traced_drawing(trace_data, entry["post_trace_transform"])
            drawings[ch] = trace_data
            continue
        historical=images[file].crop(entry["box"])
        if "plain_rail_count" in entry:
            rectified=square_plain_rails(historical,entry["threshold"],entry["plain_rail_count"])
        else:
            rectified=square_tile(historical,entry["threshold"])
        prepared=entry|{"box":(0,0,*rectified.size),"blur":0}
        drawings[ch]=trace.trace(rectified,prepared,potrace)
    drawings.update(companions["glyphs"])
    trace.assemble(family,drawings,companions["aliases"],output,metrics=recipe["font_metrics"])
    fr.write_json(output.with_suffix(".paths.json"),drawings)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    parser.add_argument("--family",type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument("--potrace",default="potrace")
    args=parser.parse_args()
    derive(args.family,args.output,args.potrace)
