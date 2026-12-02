"""Register independently printed, intact No. 8 calendar bodies from the 1898 Desk Book."""
from pathlib import Path
import argparse,hashlib,json,math
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage
ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--source',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);args=ap.parse_args()
h=args.output;im=Image.open(args.source).convert('L');k=775/im.height
# The native page was reduced to 775 pixels high for finding this grid.
x0,y0,x1,y1=[round(v/k) for v in (41,345,409,674)]
area=np.asarray(im.crop((x0,y0,x1,y1)));ink=area<151;lab,n=ndimage.label(ink);sizes=np.bincount(lab.ravel());sl=ndimage.find_objects(lab)
blocks=[]
for i in range(1,n+1):
 yy,xx=sl[i-1];w=(xx.stop-xx.start)*k;hh=(yy.stop-yy.start)*k
 if 46<w<57 and 48<hh<65 and sizes[i]*k*k>1900:blocks.append((i,xx.start+x0,yy.start+y0,xx.stop+x0,yy.stop+y0))
# February 1898 overlaps its neighboring calendars in this composition.
layout={(0,2):1,(0,3):2,(0,4):3,(0,5):4,(0,6):5,(1,0):6,(1,1):7,(2,0):13,(2,1):14,(3,0):20,(3,1):21,(4,0):27,(4,1):28}
obs={};pts=[];proto=[]
for i,l,t,r,b in blocks:
 x=(l+r)/2*k;y=(t+b)/2*k;col=round((x-71)/52.7);row=round((y-381)/61.8)
 if (row,col) in layout:obs[layout[row,col]]=(i,l,t,r,b,row,col);pts.append((1,col,row));proto.append(((l+r)/2,(t+b)/2))
assert set(obs)==set(layout.values()),(sorted(obs),blocks)
coef=np.linalg.lstsq(pts,proto,rcond=None)[0];angle=math.degrees(math.atan2(coef[1,1],coef[1,0]));result={}
for day,(i,l,t,r,b,row,col) in obs.items():
 ys=slice(t-y0,b-y0);xs=slice(l-x0,r-x0);bd=ndimage.binary_fill_holes(lab[ys,xs]==i)
 holes,num=ndimage.label((~ink[ys,xs])&bd);ha=np.bincount(holes.ravel());ha[0]=0
 mask=np.pad(bd&(~(ha[holes]>=7)),4);image=Image.fromarray(np.uint8(~mask)*255).rotate(angle,Image.Resampling.BICUBIC,expand=True,fillcolor=255).point(lambda x:0 if x<128 else 255)
 fn=f'no-8-desk-1898-{day}.png';image.convert('1').save(h/'samples'/fn)
 result[str(day)]=dict(source='American Type Founders Company Desk Book 1898, printed p. 760, archive leaf 744',row=row+1,column=col+1,box=[l,t,r,b],file=fn,ccw_degrees=angle)
(h/'secondary.json').write_text(json.dumps(dict(native_sha256=hashlib.sha256(args.source.read_bytes()).hexdigest(),cells=result),indent=2)+'\n')
