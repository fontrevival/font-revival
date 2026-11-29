"""Regenerate the calendar outlines from native impressions and measured ruled cells."""
from pathlib import Path
import argparse
import json
import sys

from PIL import Image, ImageOps

ROOT=Path.cwd()
sys.path.insert(0,str(ROOT/'scripts'))
from trace_specimen import assemble, clean_crop, trace

def rule(box, thickness):
    left,bottom,right,top=box
    l,b,r,t=left+thickness,bottom+thickness,right-thickness,top-thickness
    return (f'M{left} {bottom}V{top}H{right}V{bottom}Z'
            f'M{l} {b}H{r}V{t}H{l}Z')

def prepare(family, potrace):
    data=json.loads((family/'source/tracing.json').read_text())
    paths={' ':dict(path='',advance_width=512)}
    images={}
    for char,item in data['glyphs'].items():
        src=item['file']
        if src not in images:
            images[src]=Image.open(family/src).convert('L')
        image=images[src]
        recipe=item.get('text_recipe')
        frame=item['frame']
        border=rule(frame['box'],frame['weight'])
        advance=frame['advance_width']
        if recipe:
            mask=clean_crop(image,recipe)
            l,t,r,b=unpadded(mask)
            if t<1 or l<1 or mask.width-8-r<1 or mask.height-8-b<1:
                raise ValueError(f'Text ink hits the crop edge: {item["id"]}')
            bx0,by0,bx1,by1=item['box']
            tbox=recipe['box']
            left,bottom,right,top=frame['box']
            xratio=(right-left)/(bx1-bx0)
            yratio=(top-bottom)/(by1-by0)
            x=round(left+(l+tbox[0]-bx0)*xratio)
            y=round(top-(b+tbox[1]-by0)*yratio)
            measured=recipe|dict(height=round((b-t)*yratio),ink_width=round((r-l)*xratio),
                                 y_min=y,bearings=[x,0],advance_width=advance)
            text=trace(image,measured,potrace)
            border+=text['path']
        paths[char]={'path':border,'advance_width':advance}
    return paths, data['font_metrics']

def unpadded(mask):
    unit=ImageOps.invert(mask).getbbox()
    if not unit:raise ValueError('No text survives the crop.')
    return tuple(v-4 for v in unit)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--family',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--potrace',default='potrace')
    args=ap.parse_args()
    paths, metrics=prepare(args.family,args.potrace)
    assemble(args.family,paths,{},args.output,metrics=metrics)
