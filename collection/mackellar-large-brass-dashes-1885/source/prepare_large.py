"""Square the measured brass axis and isolate each registered dash from the number above it."""
from pathlib import Path
from itertools import groupby
import json
import numpy as np
from PIL import Image
from scipy import ndimage
def isolate(img,box):
    plane=np.array(img.crop(box).convert('L'),dtype=float);h,w=plane.shape
    # Measure the axis on the dark tapered arms outside the illustrated centre.
    xx=[];yy=[]
    for x in list(range(round(.25*w),round(.41*w),8))+list(range(round(.62*w),round(.77*w),8)):
        ys=np.flatnonzero(plane[:,x:x+3].mean(axis=1)<140)
        if len(ys):xx.append(x);yy.append(np.median(ys))
    m,c=np.polyfit(xx,yy,1);axis=m*np.arange(w)+c
    grid=np.indices((h,w),dtype=float);grid[0]+=axis[None,:]-(h//2)
    aligned=ndimage.map_coordinates(plane,grid,order=1,mode='constant',cval=255)
    paper=ndimage.median_filter(np.percentile(plane,87,axis=0),size=55)
    darkness=paper[None,:]-aligned
    mid=h//2
    # Only actual connected printable pieces intersect the brass axis.
    threshold=np.full(w,32.0);threshold[:w//4]=13;threshold[-w//4:]=13
    mask=(darkness>threshold[None,:]);labels,n=ndimage.label(mask,np.ones((3,3)))
    ids=np.unique(labels[mid-2:mid+3]);ids=ids[ids>0];areas=np.bincount(labels.ravel());valid=ids[areas[ids]>=5]
    ink=np.isin(labels,valid)
    # In the margins, tiny paper spots can fall on-axis. Restrict remote ink
    # to actual horizontal terminal runs measured in the scan.
    for j,sl in enumerate(ndimage.find_objects(labels),1):
        if sl is None or j not in valid:continue
        y,x=sl
        if (x.stop<w*.27 or x.start>w*.73) and (x.stop-x.start<1.6*(y.stop-y.start) or x.stop-x.start<5):ink[sl]&=labels[sl]!=j
    # The fine terminals occupy a few rows. Follow their measured centre across
    # the paper and exclude scratches branching above or below that line.
    for indices in [np.arange(0,int(.14*w)),np.arange(int(.86*w),w)]:
        ys=np.array([np.median(np.flatnonzero(ink[:,x])) if ink[:,x].any()else np.nan for x in indices])
        ok=np.isfinite(ys)
        if ok.sum()>2:
            centres=ndimage.median_filter(np.interp(indices,indices[ok],ys[ok]),size=35)
            ink[:,indices] &= np.abs(np.arange(h)[:,None]-centres[None,:])<=2.2
    yy,xx=np.nonzero(ink);box=(xx.min(),yy.min(),xx.max()+1,yy.max()+1)
    out=Image.fromarray(np.where(ink,0,255).astype('uint8')).crop(box)
    return Image.fromarray(np.pad(np.array(out),((7,7),(6,6)),constant_values=255))
def main(fam):
    data=json.loads((fam/'source/large-dash-registration.json').read_text())
    page=Image.open(fam/data['primary_reference']).convert('L').transpose(Image.Transpose.ROTATE_270)
    for row in data['positions']:
        isolate(page,row['reading_box']).save(fam/row['derived'])
if __name__=='__main__':main(Path(__file__).resolve().parents[1])
