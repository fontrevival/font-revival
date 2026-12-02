"""Recover hairlines and hatching against the local paper in a registered original."""
from PIL import Image
from scipy import ndimage
import numpy as np

def render(source,box,trim=(0,1),level=.40,turn=False,paper_spots=()):
    raw=source.crop(box).convert('L').transpose(Image.Transpose.ROTATE_270)
    a=np.array(raw,dtype=float);h,w=a.shape
    paper=ndimage.gaussian_filter1d(np.percentile(a,92,axis=0),max(4,w/120))
    d=np.clip(paper[None,:]-a,0,255);lo,hi=int(trim[0]*w),int(trim[1]*w)
    d[:,:lo]=0;d[:,hi:]=0
    # The level is measured relative to the ink in a short neighbourhood.
    # Light outer strokes and the denser hatched centre receive separate local cut levels.
    signal=ndimage.maximum_filter1d(np.percentile(d,99,axis=0),size=max(5,w//110))
    smooth=ndimage.gaussian_filter1d(signal,max(2,w/230))
    threshold=np.maximum(15,level*smooth)
    # Interpolated greys locate edges within a native pixel, retaining fine counters.
    fac=3
    aa=ndimage.zoom(d-threshold[None,:],fac,order=2,prefilter=True)>0
    lab,n=ndimage.label(aa,np.ones((3,3)));areas=np.bincount(lab.ravel());parts=ndimage.find_objects(lab)
    # Identify complete linework and detached internal marks from the original.
    for k,part in enumerate(parts,1):
        if part is None:continue
        ys,xs=part
        if areas[k]<max(6,fac**2*.8):
            aa[part]&=lab[part]!=k
    m=np.median(np.nonzero(aa[:,int(.25*fac*w):int(.75*fac*w)])[0]);tw=aa.shape[1];th=aa.shape[0]
    for k,part in enumerate(parts,1):
        if part is None:continue
        ys,xs=part
        if ys.stop<m-th*.43 or ys.start>m+th*.43:
            aa[part]&=lab[part]!=k
        elif (xs.stop<tw*.24 or xs.start>tw*.76) and (xs.stop-xs.start<max(6,1.15*(ys.stop-ys.start)) or min(abs(m-ys.stop),abs(m-ys.start))>th*.25 and not ys.start<m<ys.stop):
            aa[part]&=lab[part]!=k
    # Fit the average terminal inclination. Keep the deliberate rises and falls in a waved stroke.
    xs=[];ys=[]
    for j in list(range(int(tw*.10),int(tw*.20),max(4,tw//170)))+list(range(int(tw*.80),int(tw*.90),max(4,tw//170))):
        q=np.flatnonzero(aa[:,j])
        if len(q) and abs(np.median(q)-m)<th*.27:xs.append(j);ys.append(np.median(q))
    slope=np.clip(np.polyfit(xs,ys,1)[0],-.037,.037) if len(xs)>3 else 0.
    pad=int(abs(slope)*tw*.52)+5;aa=np.pad(aa,((pad,pad),(0,0)))
    grid=np.indices(aa.shape,dtype=float);grid[0]+=slope*(grid[1]-tw/2)
    aa=ndimage.map_coordinates(aa.astype('float32'),grid,order=1,mode='constant',cval=0)>.45
    y,x=np.nonzero(aa)
    out=Image.fromarray(np.pad(np.where(aa[y.min():y.max()+1,x.min():x.max()+1],0,255).astype('uint8'),((7,7),(7,7)),constant_values=255))
    if paper_spots:
        pix=np.array(out)
        for l,t,r,b in paper_spots:pix[round(t*out.height):round(b*out.height),round(l*out.width):round(r*out.width)]=255
        y,x=np.where(pix<128)
        out=Image.fromarray(np.pad(pix[y.min():y.max()+1,x.min():x.max()+1],((7,7),(7,7)),constant_values=255))
    return out.rotate(180) if turn else out

if __name__=="__main__":
    from pathlib import Path
    import json
    root=Path(__file__).resolve().parents[1]
    data=json.loads((root/"source/dash-registration.json").read_text())
    for row in data["selected"]:
        image=Image.open(root/row["reference"])
        render(image,row["native_box"],row["terminal_interval"],row["local_level"],row["turn"],row.get("paper_spots",[])).save(root/row["derived"])
