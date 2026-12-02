from pathlib import Path
import json
from hashlib import sha256
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage
from square_rule_frame import rectify
from dotted_rule_settings import measure as measure_dots, proof
from measure_rule_faces import measure, raster
def normalize(im,year,erase):
    a=np.asarray(im.convert('L'),dtype=float)
    bg=ndimage.gaussian_filter(ndimage.maximum_filter(a,size=35),8)
    contrast=np.maximum(bg-a,0)
    # Both editions include fine subordinate rules and strong shadows. Paper noise
    # is estimated from bright pixels, then a common local curve is used per crop.
    paper=6 if year==1878 else 14
    high=float(np.percentile(contrast[contrast>paper],82)) if np.any(contrast>paper) else 100
    value=np.clip((contrast-paper)/max(35,high-paper),0,1)
    out=Image.fromarray(np.uint8(255*(1-value**.84)))
    if erase:ImageDraw.Draw(out).rectangle(erase,fill=255)
    return out

def straightness(a,angle):
    h,w=a.shape
    tilt=np.tan(np.deg2rad(angle))
    axes=[]
    for src,m in ((a,tilt),(a.T,-tilt)):
        y,x=np.indices(src.shape,dtype=np.float32)
        tmp=ndimage.map_coordinates(src,(y+m*(x-src.shape[1]/2),x),order=1,mode='constant')
        sums=tmp.mean(1)
        axes.append(np.sum(np.sort(sums**3)[-27:]))
    return sum(axes)

def level(a):
    small=ndimage.zoom(a,.42,order=1)
    opts=np.arange(-1.2,1.21,.12)
    slope=max(opts,key=lambda z:straightness(small,z))
    fine=np.arange(slope-.15,slope+.17,.025)
    return float(max(fine,key=lambda z:straightness(small,z)))

def rotate(a,angle):
    return ndimage.rotate(a,angle,reshape=True,order=1,mode='constant',cval=0,prefilter=False)

if __name__=='__main__':
    root=Path(__file__).resolve().parents[1]
    inventory=json.loads((root/'source/setting-registration.json').read_text())
    for row in inventory['selected']:
        stock=row['stock'];original=Image.open(root/row['reference'])
        norm=normalize(original.crop(row['native_box']),1878,row['caption_erase'])
        if stock in (217,236):
            result,stamps,input_ink=measure_dots(norm,stock)
            assert result==row['measurement'],stock
            registered=proof(result,stamps)
        else:
            if stock==104:
                # The open frame has no complete outer border. Use its engraved horizontal rails to measure inclination.
                # The original analysis used double precision before levelling this page.
                image=(255-np.asarray(norm,dtype=float))/255
                raw=rotate(image,level(image))
                plane=dict(width=raw.shape[1],height=raw.shape[0],pad=0)
            else:
                raw,plane=rectify(norm)
                assert plane==row['frame'],stock
            b=(255-np.asarray(Image.fromarray(np.uint8(255-255*np.clip(raw,0,1))),dtype=float))/255
            result=measure(b,plane,stock)
            assert result==row['measurement'],stock
            registered=raster(b.shape[1],b.shape[0],result['polygons'])
        path=root/row['registered'];registered.save(path)
        assert sha256(path.read_bytes()).hexdigest()==row['registered_sha256'],stock
        print(stock,flush=True)
