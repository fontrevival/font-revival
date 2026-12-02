"""Measure every visible dot or dash and take native median impressions of the repeated stock."""
import numpy as np
from PIL import Image,ImageOps,ImageDraw
from scipy import ndimage
from scipy.spatial import cKDTree
def measure(image,stock):
    a=(255-np.asarray(image.convert('L'),dtype=float))/255
    # The solid centre cross establishes the setting's horizontal and vertical axes.
    ink=a>.52;labels,n=ndimage.label(ink,np.ones((3,3)))
    sizes=np.bincount(labels.ravel());sizes[0]=0;cross=labels==sizes.argmax()
    ys,xs=np.where(cross);cx=np.median(xs);cy=np.median(ys)
    index=np.arange(cross.shape[1]);cols=cross.sum(0);sel=index[(cols>=4)&(cols<np.percentile(cols[cols>0],78))&(abs(index-cx)>15)]
    yy=np.array([np.median(np.flatnonzero(cross[:,x]))for x in sel])
    slope,b=np.polyfit(sel,yy,1);tilt=float(np.rad2deg(np.arctan(slope)))
    a=ndimage.rotate(a,tilt,reshape=True,order=1,mode='constant')
    lab,n=ndimage.label(a>.43,np.ones((3,3)));sizes=np.bincount(lab.ravel());sizes[0]=0;main=sizes.argmax()
    box=ndimage.find_objects(lab);center=lab==main;yc,xc=np.where(center)
    # Measure bar ends and body, excluding the printed dots which touch the bar.
    pull=lambda vals:np.percentile(vals,[.5,99.5]).tolist()
    xmid=np.median(xc);ymid=np.median(yc)
    def rail(mask):
        lengths=[]
        for j,row in enumerate(mask):
            edges=np.flatnonzero(np.diff(np.pad(row.astype(int),1)))
            runs=list(zip(edges[::2],edges[1::2]))
            if runs:
                l,r=max(runs,key=lambda span:span[1]-span[0])
                lengths.append((j,l,r))
        longest=max(r-l for _,l,r in lengths)
        band=np.array([(j,l,r)for j,l,r in lengths if r-l>longest*.77])
        return [float(np.median(band[:,1])),int(band[:,0].min()),float(np.median(band[:,2])),int(band[:,0].max()+1)]
    hor=rail((a>.70)&center);v=rail(((a>.70)&center).T);vert=[v[1],v[0],v[3],v[2]]
    terms=[];qids=[]
    for i,s in enumerate(box,1):
        if s is None or i==main or not 3<=sizes[i]<=110:continue
        y,x=np.nonzero(lab[s]==i);y=y+s[0].start;x=x+s[1].start;weights=a[y,x]
        xx=np.average(x,weights=weights);yy=np.average(y,weights=weights)
        terms.append([xx,yy]);qids.append(i)
    arr=np.array(terms);tree=cKDTree(arr)
    distances,_=tree.query(arr,k=4)
    arr0=arr[(distances[:,1]<21)&(distances[:,3]<33)]
    sets={'horizontal':[],'vertical':[]}
    ox,oy=(hor[0]+hor[2])/2,(vert[1]+vert[3])/2
    planes={};views=[];measurement=[]
    for x,y in arr0:
        direction='horizontal' if abs(x-ox)>abs(y-oy) else 'vertical'
        sets[direction].append([round(float(x),3),round(float(y),3)])
    # A separate median of equivalent printed marks records the small difference
    # between the side-facing and upright rules without copying isolated paper damage.
    zz=np.arange(-8,8.001,.25);sy,sx=np.meshgrid(zz,zz,indexing='ij')
    for direction,pts in sets.items():
        values=[]
        for x,y in pts:
            values.append(ndimage.map_coordinates(a,[sy+y,sx+x],order=1,mode='constant'))
        stamp=np.median(values,axis=0);mask=stamp>.45
        ll,nn=ndimage.label(mask,np.ones((3,3)));mid=ll[len(zz)//2,len(zz)//2]
        if not mid:raise ValueError('Empty central stamp')
        s=(ll==mid);planes[direction]=s
    return dict(deskew_degrees=round(tilt,5),width=a.shape[1],height=a.shape[0],cross_rectangles=[hor,vert],centers=sets,measured_counts={k:len(v)for k,v in sets.items()},component_count=n,stamp_pitch=.25),planes,a
def proof(row,stamps,scale=3):
    w,h=row['width'],row['height'];reg=Image.new('L',(w*scale,h*scale),255);d=ImageDraw.Draw(reg)
    for l,t,r,b in row['cross_rectangles']:d.rectangle((l*scale,t*scale,r*scale-1,b*scale-1),fill=0)
    for direction,pts in row['centers'].items():
        mask=Image.fromarray(np.uint8(stamps[direction])*255)
        stamp=mask.resize((round(mask.width*scale/4),round(mask.height*scale/4)),Image.Resampling.LANCZOS)
        for x,y in pts:reg.paste(0,(round(x*scale-stamp.width/2),round(y*scale-stamp.height/2),round(x*scale-stamp.width/2)+stamp.width,round(y*scale-stamp.height/2)+stamp.height),stamp)
    return reg
