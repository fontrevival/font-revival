"""Register the scan to the squared edges of the brass and recover its rail profile."""
from pathlib import Path
import json
import numpy as np
from PIL import Image
from scipy import ndimage

def squared_profile(original,box,stock):
    a=np.array(original.crop(box).convert('L'),dtype=float)
    bands=np.array([np.median(x,axis=1)for x in np.array_split(a,44,axis=1)])
    # Constant ruled metal repeats the same cross section across the width.
    # Register the bands to the central region to remove camera roll and edge ink.
    base=bands[22];central=base-base.mean(); aligned=[]
    for band in bands[3:-3]:
        test=band-band.mean()
        shifts=np.arange(-7,7.1,.125)
        scores=[np.dot(central,ndimage.shift(test,dy,order=1,mode='nearest')) for dy in shifts]
        aligned.append(ndimage.shift(band,shifts[np.argmax(scores)],order=1,mode='nearest'))
    intensity=np.median(aligned,axis=0)
    # The laminated rule retains interior hairlines visible in a dense ink field.
    if stock==17:
        local=ndimage.gaussian_filter1d(intensity,2.5)
        mask=(intensity<132)&((intensity<local-4)|(intensity<55))
    else:
        mask=intensity<(126 if stock==15 else 93)
    y=np.flatnonzero(mask);mask=mask[y[0]:y[-1]+1]
    cut=np.tile(np.where(mask,0,255).astype('uint8')[:,None],(1,560))
    return Image.fromarray(np.pad(cut,((10,10),(8,8)),constant_values=255))
def main(family):
    inv=json.loads((family/'source/profile-registration.json').read_text())
    for v in inv:
        img=Image.open(family/v['source']).convert('L')
        if v['stock']==147:
            out=img.crop(v['box'])
        else:out=squared_profile(img,v['box'],v['stock'])
        out.save(family/v['derived'],optimize=False)
if __name__=='__main__':main(Path(__file__).resolve().parents[1])
