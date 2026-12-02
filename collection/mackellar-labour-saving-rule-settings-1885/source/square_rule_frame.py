"""Square rule frames using four independently measured printed sides."""
from PIL import Image,ImageDraw,ImageOps
import numpy as np
from scipy import ndimage
def edge(a,high):
    h,w=a.shape;xx=np.arange(int(w*.18),round(w*.82),2)
    centre_y=int(h*.965) if high else int(h*.035)
    yy=np.arange(max(0,centre_y-int(h*.045)),min(h,centre_y+int(h*.045)))
    best=(-1,None,None)
    for slope in np.arange(-.032,.0325,.0008):
        ys=yy[:,None]+slope*(xx-w/2)
        xxg=np.broadcast_to(xx[None,:],ys.shape)
        intens=ndimage.map_coordinates(a,[ys,xxg],order=1,mode='nearest')
        mean=np.quantile(intens,.30,axis=1)*.45+intens.mean(1)*.55
        idx=mean.argmax()
        if mean[idx]>best[0]:best=(float(mean[idx]),float(slope),float(yy[idx]))
    quality,m,b=best
    fit=[]
    for x in xx[::4]:
        predicted=b+m*(x-w/2)
        cut=np.arange(max(0,round(predicted)-13),min(h,round(predicted)+14))
        line=a[cut,x-1:x+2].mean(1);peak=np.argmax(line)
        good=cut[line>.5*line[peak]]
        groups=np.split(good,np.flatnonzero(np.diff(good)>1)+1)
        opts=[g for g in groups if len(g) and np.min(abs(g-predicted))<4]
        if opts:
            covered=min(opts,key=lambda group:abs(group.mean()-predicted))
            fit.append((x,np.average(covered,weights=a[covered,x]+.001)))
    if len(fit)>4:
        x,y=np.array(fit).T
        for _ in range(2):
            slope,offset=np.polyfit(x,y,1)
            ok=abs(y-(slope*x+offset))<2.4
            if ok.sum()<5:break
            x,y=x[ok],y[ok]
        return float(slope),float(offset),quality
    return m,b-m*w/2,quality
def corner(h,v):
    m,b,_=h;s,d,_=v
    x=(s*b+d)/(1-s*m);return x,m*x+b
def rectify(im):
    a=(255-np.asarray(im.convert('L'),dtype=np.float32))/255;top,bottom=edge(a,False),edge(a,True)
    left,right=edge(a.T,False),edge(a.T,True)
    corners=np.array([corner(top,left),corner(top,right),corner(bottom,right),corner(bottom,left)])
    w=round((np.linalg.norm(corners[1]-corners[0])+np.linalg.norm(corners[2]-corners[3]))/2);h=round((np.linalg.norm(corners[3]-corners[0])+np.linalg.norm(corners[2]-corners[1]))/2)
    pad=14
    yy,xx=np.indices((h+pad*2+1,w+pad*2+1),dtype=float);u=(xx-pad)/w;v=(yy-pad)/h
    grid=np.array([(1-u)*(1-v)*corners[0,j]+u*(1-v)*corners[1,j]+u*v*corners[2,j]+(1-u)*v*corners[3,j] for j in (1,0)])
    out=ndimage.map_coordinates(a,grid,order=1,mode='constant')
    return out,dict(width=w,height=h,pad=pad,corners=np.around(corners,3).tolist(),edges=[list(t) for t in (top,right,bottom,left)])
