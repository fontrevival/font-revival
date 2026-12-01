"""Recover the seven directly printed weekday labels of each sectional calendar."""
import argparse,json
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
import numpy as np
from scipy import ndimage
parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--source',type=Path,required=True);parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
h=args.output;raw=Image.open(args.source).convert('L');k=min(650/raw.width,900/raw.height)
data=json.loads((h/'dates.json').read_text())['series'];recs=[]
bands={8:(206,234),6:(589,617),5:(624,650)}
out=Image.new('RGB',(1030,280),'white');draw=ImageDraw.Draw(out)
for j,case in enumerate((8,5,6)):
 record=data[str(case)];top,bottom=bands[case];t,b=round((top-20)/k),round((bottom-20)/k)
 for c,label in enumerate(('Sun','Mon','Tue','Wed','Thu','Fri','Sat')):
  cell=record['cells'][c]['original_cell'];x=(cell[0]+cell[2])/2; w=(cell[2]-cell[0]);l,r=round(x-.48*w),round(x+.48*w)
  box=[l,t,r,b];ink=np.array(raw.crop(box))<144;lab,n=ndimage.label(ink);areas=np.bincount(lab.ravel());sl=ndimage.find_objects(lab)
  keep=[]
  for i in range(1,n+1):
   yy,xx=sl[i-1];hh=yy.stop-yy.start;ww=xx.stop-xx.start
   if areas[i]<40 or hh<(b-t)*.21 or yy.start<2 or yy.stop>=(b-t)-1 or xx.start==0 or xx.stop==r-l or ww<4:continue
   keep.append(i)
  flag=np.isin(lab,keep);ys,xs=np.nonzero(flag);assert len(keep)>=1,(case,label,keep)
  e=[int(xs.min())-3,int(ys.min())-3,int(xs.max())+4,int(ys.max())+4];
  # The dot on i is a separate printed component within the label's cap height.
  extra=[i for i in range(1,n+1) if areas[i]>=5 and (z:=sl[i-1]) and z[0].start>=e[1]-1 and z[0].stop<=e[3]+1 and z[1].start>=e[0] and z[1].stop<=e[2]]
  flag=np.isin(lab,keep+extra);mask=Image.fromarray(np.uint8(~flag)*255).crop(e)
  mask=ImageOps.expand(mask,border=4,fill=255).rotate(record['measured_ccw_degrees'],Image.Resampling.BICUBIC,expand=True,fillcolor=255).point(lambda v:0 if v<128 else 255)
  fn=f'no-{case}-{label.lower()}.png';mask.convert('1').save(h/'samples'/fn);ph=mask.copy();ph.thumbnail((135,61));out.paste(ph,(c*145+3,j*92+21));draw.text((c*145+3,j*92+2),f'No.{case} {label}',fill='black')
  recs.append(dict(case=case,word=label,file=fn,search_box=box,native_box=[l+e[0],t+e[1],l+e[2],t+e[3]],separate_ink_components=len(keep)))
out.save(h/'weekdays-proof.png');(h/'weekdays.json').write_text(json.dumps(recs,indent=2)+'\n')
