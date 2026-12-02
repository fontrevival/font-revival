"""Recreate the original Series 72 negative-aperture master from labelled source crops."""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageFilter
from scipy import ndimage as ndi
import numpy as np
from fontTools.pens.roundingPen import RoundingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from trace_specimen import assemble, require_potrace, trace_mask, trace_transform


def shape(gray,limit):
    ink=np.asarray(gray)<limit
    labels,total=ndi.label(ink)
    sizes=np.bincount(labels.ravel())
    sizes[0]=0
    exterior=ndi.binary_fill_holes(labels==np.argmax(sizes))
    coordinates=np.nonzero(exterior)
    if not len(coordinates[0]):
        raise ValueError('Source tile silhouette missing')
    y,x=coordinates
    bounds=(min(x),min(y),max(x)+1,max(y)+1)
    x0,y0,x1,y1=bounds
    face=ink[y0:y1,x0:x1]
    exterior=exterior[y0:y1,x0:x1]
    slots=exterior & ~face
    labels,_=ndi.label(slots)
    counts=np.bincount(labels.ravel())
    counts[0]=0
    # Preserve distinct umlaut dots and punctuation holes. Removing single
    # isolated uninked paper pixels does not alter a source letter aperture.
    slots=counts[labels]>=2
    return exterior,slots


def smooth_mask(mask, dimensions=(162,156), symmetric=False):
    if symmetric:
        values=np.asarray(mask,dtype=np.float32)
        values=(values+values[:,::-1]+values[::-1,:]+values[::-1,::-1])/4
    else:
        values=mask
    tagged=Image.fromarray(np.uint8(values*255))
    enlarged=tagged.resize(dimensions,Image.Resampling.BICUBIC).filter(ImageFilter.GaussianBlur(2.5))
    return np.asarray(enlarged)>=127


def outline_from_mask(mask, rule, potrace):
    traced=trace_mask(mask,rule,potrace)
    transform,advance=trace_transform(traced,rule)
    result=SVGPathPen(None)
    traced.replay(TransformPen(RoundingPen(result),transform))
    return {'path':result.getCommands(),'advance_width':advance}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',required=True,type=Path)
    parser.add_argument('--potrace',default='potrace')
    args=parser.parse_args()
    require_potrace(args.potrace)
    family=Path(__file__).resolve().parents[1]
    recipe=json.loads((family/'source/tracing.json').read_text())
    images={}
    files={e['file'] for e in recipe['glyphs'].values()}
    for name in files:
        with Image.open(family/name) as source:
            images[name]=source.convert('L')
    template=recipe['blank_template']
    dims=tuple(recipe['mask_dimensions'])
    body,_=shape(images[template['file']].crop(template['box']),template['threshold'])
    outline=smooth_mask(body,dims,symmetric=template['symmetry'])
    results={}
    for char,entry in recipe['glyphs'].items():
        _,aperture=shape(images[entry['file']].crop(entry['box']),entry['threshold'])
        opening=smooth_mask(aperture,dims)
        mask=Image.fromarray(np.uint8(~(outline & ~opening))*255)
        results[char]=outline_from_mask(mask,recipe['trace_rule'],args.potrace)
    results[' ']=dict(path='',advance_width=recipe['space_advance'])
    assemble(family,results,{},args.output,'',recipe['font_metrics'],{})


if __name__=='__main__':
    main()
