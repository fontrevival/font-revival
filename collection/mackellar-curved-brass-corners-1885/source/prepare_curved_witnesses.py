"""Separate each printed rule and square its two measured arms."""

from collections import deque
from hashlib import file_digest
import json
from math import cos,pi,sin
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageOps


def fitted_rule(size,fit):
    scale=4
    field=Image.new("L",(size[0]*scale,size[1]*scale),255)
    d=ImageDraw.Draw(field)
    r=fit["radius"]
    right,bottom=fit["axes"]
    left,upper=fit["ends"]
    turn=[(right-r+r*cos(pi*n/180),bottom-r+r*sin(pi*n/180))
          for n in range(0,91)]
    coordinates=[(right,upper),*turn,(left,bottom)]
    d.line([(round(x*scale),round(y*scale)) for x,y in coordinates],fill=0,
           width=round(fit["rule_weight"]*scale),joint="curve")
    return field.resize(size,Image.Resampling.LANCZOS)


def prepare(family):
    entries=json.loads((family/"source/corner-preparation.json").read_text())
    for row in entries:
        original=family/row["source"]
        with original.open("rb") as file:
            assert file_digest(file,"sha256").hexdigest()==row["native_sha256"],original
        with Image.open(original) as page:
            contact=page.convert("L").crop(tuple(row["native_box"]))
        if row["close_short_scan_gaps"]:
            contact=contact.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))
        allowed=contact.point(lambda value:0 if value<row["threshold"] else 255)
        source=allowed.load()
        retained=Image.new("L",allowed.size,255)
        pixels=retained.load()
        width,height=allowed.size
        seed=tuple(row["seed"])
        assert source[seed]==0
        queue=deque([seed])
        pixels[seed]=0
        while queue:
            x,y=queue.popleft()
            for ny in range(max(0,y-1),min(height,y+2)):
                for nx in range(max(0,x-1),min(width,x+2)):
                    if source[nx,ny]==0 and pixels[nx,ny]==255:
                        pixels[nx,ny]=0
                        queue.append((nx,ny))
        pad=ImageOps.expand(retained,border=8,fill=255)
        dy_dx=row["horizontal_slope"]
        dx_dy=row["vertical_slope"]
        xy=(1,dx_dy,-dx_dy*pad.height/2,dy_dx,1,-dy_dx*pad.width/2)
        squared=pad.transform(pad.size,Image.Transform.AFFINE,xy,
                             resample=Image.Resampling.BICUBIC,fillcolor=255)
        if "fitted_rule" in row:
            squared=fitted_rule(squared.size,row["fitted_rule"])
        squared.save(family/row["prepared"])


if __name__=="__main__":
    prepare(Path(__file__).resolve().parents[1])
