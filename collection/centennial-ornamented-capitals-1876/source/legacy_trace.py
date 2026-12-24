"""Prepare Centennial ornamented capitals from the registered original JP2."""
import argparse
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter, ImageOps
from scipy.ndimage import gaussian_filter, label
from trace_specimen import assemble, require_potrace, trace_mask, trace_transform
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

def isolate(image, entry):
    crop=image.crop(entry['box']).convert('L')
    radius=entry['paper_radius']
    paper=crop.filter(ImageFilter.MaxFilter(2*radius+1)).filter(ImageFilter.GaussianBlur(radius/3))
    val=np.minimum(255,np.asarray(crop,dtype=np.float32)*255/np.asarray(paper))
    relief=val+entry['unsharp_amount']*(val-gaussian_filter(val,entry['unsharp_sigma']))
    selection=relief<entry['threshold']
    for row,(lo,hi) in enumerate(zip(entry['left'],entry['right'])):
        selection[row,:lo]=False
        selection[row,hi:]=False
    for x0,y0,x1,y1 in entry.get('exclude',[]):
        selection[y0:y1,x0:x1]=False
    regions,_=label(selection,np.ones((3,3),dtype=int))
    sizes=np.bincount(regions.ravel())
    keep=sizes>=entry['component_min_area']
    keep[0]=False
    return ImageOps.expand(Image.fromarray(np.where(keep[regions],0,255).astype('uint8')),
                           border=3,fill=255)

def draw(image, entry, potrace):
    mask=isolate(image,entry)
    rec=trace_mask(mask,entry,potrace)
    pos=BoundsPen(None)
    rec.replay(pos)
    bbox=pos.bounds
    assert bbox is not None
    x0,y0,x1,y1=bbox
    mask_baseline=mask.height-3-(entry['baseline']-entry['box'][1])
    scale=entry['scale']/10
    geometry=scale,0,0,scale,entry['left_bearing']-x0*scale,-mask_baseline*10*scale
    pen=SVGPathPen(None)
    rec.replay(TransformPen(pen,geometry))
    advance=round((x1-x0)*scale+entry['left_bearing']+entry['right_bearing'])
    return {'path':pen.getCommands(),'advance_width':advance}

def prepare(family, output, potrace):
    require_potrace(potrace)
    spec=json.loads((family/'source/engraving-impressions.json').read_text())
    companion=json.loads((family/'source/companions.json').read_text())
    files={entry['file'] for entry in spec['glyphs'].values()}
    raw={file:Image.open(family/file).convert('L') for file in files}
    glyphs={ch:draw(raw[e['file']],e,potrace) for ch,e in spec['glyphs'].items()}
    glyphs.update(companion['glyphs'])
    assemble(family,glyphs,companion['aliases'],output,metrics=spec['font_metrics'])

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',required=True,type=Path)
    parser.add_argument('--potrace',default='potrace')
    args=parser.parse_args()
    prepare(Path(__file__).resolve().parents[1],args.output,args.potrace)

if __name__=='__main__':
    main()
