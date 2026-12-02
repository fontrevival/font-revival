from pathlib import Path
import json
import numpy as np
from scipy import ndimage,signal
from scipy.optimize import least_squares
from PIL import Image

def measure(source,box):
    im=source.crop(box).convert('L');a=np.array(im,dtype=float);h,w=a.shape
    # Use the outer engraved field on both sides. Internal text and moulding are excluded.
    ys,xs=np.indices(a.shape);q=np.clip(ndimage.percentile_filter(a,80,size=(13,1))-a,0,255)
    select=(xs>w*.06)&(xs<w*.94)&(ys>h*.05)&(ys<h*.95)
    c=(xs-w/2)/(w*.40);r=(ys-h/2)/(h*.42)
    select&=c*c+r*r>1.18
    points=q*select;yy,xx=np.where(points>17);weights=points[yy,xx];xc=w/2
    candidates=np.linspace(-.013,.013,105);scores=[]
    for slope in candidates:
        rows=np.rint(yy-(xx-xc)*slope).astype(int)
        profile=np.bincount(rows,weights,minlength=h+3)
        scores.append(np.dot(profile,profile))
    slope=candidates[np.argmax(scores)]
    grid=np.indices(a.shape,dtype=float);grid[0]+=slope*(grid[1]-xc)
    b=ndimage.map_coordinates(a,grid,order=1,mode='constant',cval=np.percentile(a,90))
    ink=np.maximum(0,ndimage.percentile_filter(b,90,size=(11,1))-b)
    # Assemble a profile from the two solid outer vertical strips, clear of all inscriptions.
    profile=(np.percentile(ink[:,int(.012*w):int(.15*w)],94,axis=1)+np.percentile(ink[:,int(.85*w):int(.988*w)],94,axis=1))
    peaks=signal.find_peaks(profile,prominence=max(13,profile.max()*.12),distance=2)[0]
    gap=np.median(np.diff(peaks)); assert 2<gap<10,(gap,len(peaks))
    # Isolate the consecutive run of ruled rows and exclude isolated material above or below the cut.
    blocks=np.split(peaks,np.flatnonzero(np.diff(peaks)>gap*1.7)+1);peaks=max(blocks,key=len)
    lefts=[];rights=[]
    for y in peaks:
        yes=ink[y]>max(12,profile[y]*.19)
        xx=np.flatnonzero(yes)
        lefts.append(xx[0]);rights.append(xx[-1])
    l,rr=map(float,(np.median(lefts),np.median(rights)))
    xmid=(l+rr)/2;ymid=(peaks[0]+peaks[-1])/2
    result=[]
    for y in peaks:
        # Half-height measurements use primarily the solid left and right margins.
        height=profile[y];j=int(y);k=int(y)
        while j>0 and profile[j-1]>height*.48:j-=1
        while k+1<h and profile[k+1]>height*.48:k+=1
        top=j-(profile[j]-height*.48)/max(1,profile[j]-profile[j-1]);bot=k+(profile[k]-height*.48)/max(1,profile[k]-profile[k+1])
        at=ink[y]
        mask=at>max(13,height*.18)
        mask[:max(0,int(l)-4)]=False;mask[min(w,int(rr)+5):]=False
        mask=ndimage.binary_closing(mask,structure=np.ones(5))
        # The inner title rings are separated by paper from the ruled metal face.
        # Only runs reaching either external edge belong to it.
        segments=ndimage.find_objects(ndimage.label(mask)[0]);pairs=[]
        for row in segments:
            span=row[0];x1=span.start;x2=span.stop
            if x2-x1>=4 and (x1<l+11 or x2>rr-11):
                pairs.append([float(x1),float(x2)])
        if not pairs:continue
        result.append(dict(y=int(y),top=round(float(top),2),bottom=round(float(bot),2),spans=pairs))
    return dict(slope=round(float(slope),7),pitch=round(float(gap),3),crop=box,rows=result)

def aperture(im,box,slope,ys,lefts):
    a=np.array(im.crop(box).convert('L'),dtype=float);h,w=a.shape
    grid=np.indices(a.shape,dtype=float);grid[0]+=slope*(grid[1]-w/2)
    aligned=ndimage.map_coordinates(a,grid,order=1,mode='nearest')
    grey=ndimage.gaussian_filter(aligned,(3.4,2.2));l,rr=lefts;w0=rr-l;t,b=ys[0],ys[-1];h0=b-t
    cx=w0*.5+l;cy=(t+b)/2;rx=w0*.465;ry=h0*.445
    theta=np.linspace(0,2*np.pi,180,endpoint=False)
    # An inward ray passes from the engraved hatch to the paper of the aperture.
    # Reject directions at which the outer cut edge falls in the comparison interval.
    def sample(angle,radii):
        points=np.array([cy+np.sin(angle)*ry*radii,cx+np.cos(angle)*rx*radii])
        return ndimage.map_coordinates(grey,points,order=1,mode='nearest')
    xs=[];ypts=[]
    for ang in theta:
        radii=np.arange(.85,1.115,.002)
        contrast=sample(ang,radii-.016)-sample(ang,radii+.016)
        xx=cx+np.cos(ang)*rx*radii;yy=cy+np.sin(ang)*ry*radii
        inside=(xx>l+4)&(xx<rr-4)&(yy>t+4)&(yy<b-4)
        if not inside.any():continue
        j=np.argmax(np.where(inside,contrast,-1e4))
        if contrast[j]>10:xs.append(xx[j]);ypts.append(yy[j])
    x=np.array(xs);y=np.array(ypts)
    def resid(p):
        c,d,rx,ry=p
        return (np.sqrt(((x-c)/rx)**2+((y-d)/ry)**2)-1)*min(rx,ry)
    fit=least_squares(resid,[cx,cy,rx,ry],loss='soft_l1',f_scale=1.4)
    pos=fit.x;err=np.abs(resid(pos))
    return pos,float(np.median(err)),int((err<3).sum())

def fit(data,key,year,source):
    rows=data['rows'];good=[r for r in rows if len(r['spans'])==2]
    outer=np.array([[r['spans'][0][0],r['spans'][-1][-1]]for r in rows])
    l,rr=np.median(outer,axis=0);width=rr-l
    ys=np.array([r['y'] for r in rows]);t,b=ys[0],ys[-1];height=b-t
    # Removing the measured drift of the outer edges squares the original rectangle.
    left=np.array([r['spans'][0][0] if r['spans'][0][0]<l+12 else np.nan for r in rows])
    ok=np.isfinite(left);m,c=np.polyfit(ys[ok],left[ok],1)
    x=np.array([r['spans'][i][1-i]-(m*r['y']+c) for r in good for i in [0,1]])
    y=np.repeat(np.array([r['y']for r in good]),2);side=np.tile([-1,1],len(good))
    def residual(p):
        cx,cy,rx,ry=p
        return cx+side*rx*np.sqrt(np.maximum(0,1-((y-cy)/ry)**2))-x
    result=least_squares(residual,[width*.5,(t+b)/2,width*.44,height*.44],loss='soft_l1',f_scale=1.8,
      bounds=([width*.40,t+height*.4,width*.33,height*.35],[width*.60,t+height*.60,width*.52,height*.54]))
    cx,cy,rx,ry=result.x
    error=float(np.median(abs(residual(result.x))))
    if key=='landscape':
        ys_edge=ys if year=='1885' else [12,ys[-1]]
        coords,error,observed=aperture(source,data['crop'],data['slope'],ys_edge,(l,rr))
        cx,cy,rx,ry=coords;cx-=l
        assert observed>=90,(year,observed,error)
    dh=[r['bottom']-r['top'] for r in rows];pitch=np.median(np.diff(ys))
    thickness=np.median([v for v in dh if pitch*.19<v<pitch*.86])
    # The source plate uses equally spaced parallel rule. Preserve the actual rail count
    # and the optical thickness of the measured field, eliminating paper pinholes.
    ys_regular=np.linspace(t,b,len(rows));rails=[]
    for i,ypos in enumerate(ys_regular):
        q=1-((ypos-cy)/ry)**2
        spans=[[0,width]] if q<=0 else [[0,cx-rx*np.sqrt(q)],[cx+rx*np.sqrt(q),width]]
        rails.append(dict(top=round(ypos-t,3),bottom=round(ypos-t+thickness,3),spans=np.around(spans,3).tolist()))
    return dict(width=round(width,3),height=round(height+thickness,3),thickness=round(thickness,3),count=len(rails),measured_pitch=round(pitch,3),ellipse_relative=np.around([cx/width,(cy-t)/height,rx/width,ry/height],6).tolist(),fit_median_pixels=round(error,2),rails=rails)

if __name__=="__main__":
    root=Path(__file__).resolve().parents[1]
    spec=json.loads((root/"source/rail-registration.json").read_text())
    for row in spec["casts"]:
        source=Image.open(root/row["reference"])
        result=fit(measure(source,row["native_box"]),row["shape"],row["year"],source)
        assert result==row["measured"],row["id"]
        print(row["id"],result["count"],"rails")
