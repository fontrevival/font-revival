"""Level and register native Glyptic ornament impressions."""
from pathlib import Path
import json
from hashlib import sha256
import numpy as np
from scipy import ndimage
from PIL import Image,ImageOps

def prepare(im,rec):
    a=np.asarray(im.convert('L').crop(rec['box']),float)
    paper=ndimage.percentile_filter(a,88,size=25)
    depth=np.maximum(0,paper-a)
    cap=max(35,np.percentile(depth,98))
    floor=rec['floor']
    ink=np.clip((depth-floor)/max(1,cap-floor),0,1)**rec['gamma']
    if 'bead_exposure' in rec:
        exposure=rec['bead_exposure']
        mask=np.zeros(ink.shape,float)
        x0,y0=rec['box'][:2]
        for x,y,right,bottom in exposure['native_boxes']:
            mask[y-y0:bottom-y0,x-x0:right-x0]=1
        mask=ndimage.gaussian_filter(mask,exposure['feather'])
        clean=np.clip((depth-exposure['floor'])/max(1,cap-exposure['floor']),0,1)**exposure['gamma']
        ink=ink*(1-mask)+clean*mask
    result=Image.fromarray(np.uint8(255-255*np.clip(ndimage.zoom(ink,5,order=3),0,1)))
    result=result.rotate(rec.get('angle',0),resample=Image.Resampling.BICUBIC,expand=True,fillcolor=255)
    bb=result.point(lambda x:255 if x<177 else 0).getbbox()
    return ImageOps.expand(result.crop(bb),border=7,fill=255)
if __name__=='__main__':
    p=Path(__file__).resolve().parents[1];rows=json.loads((p/'source/glyptic-ornament-registration.json').read_text())
    for rec in rows:
        f=p/rec['native'];assert sha256(f.read_bytes()).hexdigest()==rec['native_sha256']
        dest=p/rec['registered'];prepare(Image.open(f),rec).save(dest)
        assert sha256(dest.read_bytes()).hexdigest()==rec['registered_sha256']
