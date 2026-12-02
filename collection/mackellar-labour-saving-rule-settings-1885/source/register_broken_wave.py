"""Recover a short complete setting of MacKellar's two-stroke broken wave, No. 264."""
from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from scipy import ndimage
from PIL import Image,ImageOps

def recover(im,recipe):
    x,y,X,Y=recipe['native_box']
    a=np.asarray(im.convert('L').crop((x,y,X,Y)),float)
    ink=np.maximum(0,np.percentile(a,92,axis=0)-a)
    h,w=a.shape; yy,xx=np.indices(a.shape,dtype=float)
    leveled=ndimage.map_coordinates(ink,[yy+recipe['slope']*(xx-w/2),xx],order=1)
    top,bottom=recipe['registered_rows']
    band=leveled[top:bottom]
    # Register the separate impressions at their measured fractional pitch.
    # Combining repetitions on the original plate removes local paper grain.
    pitch=recipe['pitch'];size=round(8*pitch);phases=np.arange(size)*pitch/size
    gy=np.arange(0,band.shape[0]-1,1/8)
    yv=np.broadcast_to(gy[:,None],(len(gy),size))
    periods=[]
    for j in range(recipe['periods']):
        xs=recipe['start_x']+j*pitch+phases
        periods.append(ndimage.map_coordinates(band,[yv,np.broadcast_to(xs,yv.shape)],order=3))
    face=np.median(np.stack(periods),axis=0)
    floor=np.percentile(face,22);ceiling=np.percentile(face,96)
    face=np.clip((face-floor)/max(1,ceiling-floor),0,1)
    # Choose the deepest printed gap as the join so both angled strokes are whole.
    empty=face.max(axis=0);idx=int(np.argmin(ndimage.gaussian_filter1d(empty,2,mode='wrap')))
    face=np.roll(face,-idx,axis=1)
    out=Image.fromarray(np.uint8(255-255*np.tile(face,(1,4))))
    bb=out.point(lambda px:255 if px<190 else 0).getbbox()
    out=ImageOps.expand(out.crop(bb),5,fill=255)
    count=ndimage.label(np.asarray(out)<145,np.ones((3,3)))[1]
    assert count==8,count
    return out

if __name__=='__main__':
    root=Path(__file__).resolve().parents[1]
    row=json.loads((root/'source/broken-wave-registration.json').read_text())
    file=root/row['native'];assert sha256(file.read_bytes()).hexdigest()==row['native_sha256']
    out=root/row['registered'];recover(Image.open(file),row).save(out)
    assert sha256(out.read_bytes()).hexdigest()==row['registered_sha256']
