"""Regenerate the native frame masks from registered historical images."""
from argparse import ArgumentParser
from hashlib import file_digest
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage


def paper_normalize(gray,vertical,horizontal):
    # Maxima along nearly vertical strips follow the slow column-wise change
    # in the binding shadow. The narrow cross-strip filter retains the shadow
    # baseline between printed stems rather than sampling distant bright paper.
    high=ndimage.maximum_filter1d(gray,vertical,axis=0,mode='nearest')
    high=ndimage.maximum_filter1d(high,horizontal,axis=1,mode='nearest')
    paper=ndimage.gaussian_filter(high.astype(np.float32),sigma=(vertical/5,horizontal/5))
    return np.minimum(gray.astype(np.float32)*255/np.maximum(paper,1),255).astype(np.uint8)


def native_aperture(gray,settings):
    labels,_=ndimage.label(gray>settings['paper_threshold'])
    area=np.bincount(labels.ravel())
    slices=ndimage.find_objects(labels)
    x0,y0,x1,y1=settings['envelope']
    bounded=[]
    for index in np.flatnonzero(area>=settings['minimum_area']):
        if index==0:
            continue
        y,x=slices[index-1]
        if x0<=x.start<x.stop<=x1 and y0<=y.start<y.stop<=y1:
            bounded.append((index,(y,x)))
    if len(bounded)!=1:
        raise ValueError('The exact white aperture is absent or ambiguous.')
    label,location=bounded[0]
    mask=np.zeros(gray.shape,dtype=bool)
    mask[location]=ndimage.binary_fill_holes(labels[location]==label)
    return mask


def recover(row,original,destination):
    with original.open('rb') as stream:
        assert file_digest(stream,'sha256').hexdigest()==row['native_sha256']
    with Image.open(original) as im:
        crop=im.crop(row['native_box']).convert('L')
    gray=np.asarray(crop)
    normalized=paper_normalize(gray,**row['paper_window']) if 'paper_window' in row else gray.copy()
    if 'aperture' in row:
        normalized[native_aperture(gray,row['aperture'])]=255
    prepared=Image.fromarray(normalized)
    paint=ImageDraw.Draw(prepared)
    for rectangle in row['exclusion_rectangles']:
        paint.rectangle(rectangle,fill=255)
    for polygon in row['exclusion_polygons']:
        paint.polygon([tuple(point) for point in polygon],fill=255)
    result=np.asarray(prepared)<row['threshold']
    labels,n=ndimage.label(result)
    area=np.bincount(labels.ravel(),minlength=n+1)
    retained=area>=26
    retained[0]=False
    mask=Image.fromarray(retained[labels]).point(lambda value:0 if value else 255)
    destination.parent.mkdir(parents=True,exist_ok=True)
    mask.save(destination,optimize=True)


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('family',type=Path)
    path=parser.parse_args().family
    value=json.loads((path/'source/frame-recovery.json').read_text())
    for row in value['impressions']:
        recover(row,path/row['native_filename'],path/row['recovered_file'])


if __name__=='__main__':
    main()
