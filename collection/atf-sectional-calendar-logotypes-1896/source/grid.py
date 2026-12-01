"""Fit each date grid to independently isolated source blocks and register all dates and blank bodies."""
from pathlib import Path
import json,calendar,math,hashlib
import numpy as np
from scipy import ndimage
from PIL import Image,ImageDraw
import argparse
cli=argparse.ArgumentParser(description=__doc__)
cli.add_argument('--source',type=Path,required=True)
cli.add_argument('--output',type=Path,required=True)
args=cli.parse_args()
h=args.output;h.mkdir(parents=True,exist_ok=True)
raw=Image.open(args.source).convert('L');k=min(650/raw.width,900/raw.height)
spec={8:([342,235,614,507],7),5:([118,647,302,810],8),6:([357,617,614,809],12)}
def feat(r,c):return [1,c,r,c*r,c*c,r*r]
def write(p,r):p.write_text(json.dumps(r,indent=2)+'\n')
allsets={};out=Image.new('RGB',(1110,690),'white');draw=ImageDraw.Draw(out);samples=h/'samples';samples.mkdir(exist_ok=True)
for si,(case,(b,month)) in enumerate(spec.items()):
 bbox=[round(b[0]/k),round((b[1]-20)/k),round(b[2]/k),round((b[3]-20)/k)]
 local=np.array(raw.crop(bbox));ink=local<143;H,W=ink.shape;nom=ink.size/42
 archive={};isolated={}
 for shrink in (1,5,13):
  lab,n=ndimage.label(ndimage.minimum_filter(ink,size=shrink));areas=np.bincount(lab.ravel());sl=ndimage.find_objects(lab)
  for j in range(1,n+1):
   yy,xx=sl[j-1];ww=xx.stop-xx.start;hh=yy.stop-yy.start
   if not (.23*nom<areas[j]<1.2*nom and .67*W/7<ww<1.17*W/7 and .74*H/6<hh<1.22*H/6):continue
   x=(xx.start+xx.stop-1)/2;y=(yy.start+yy.stop-1)/2;col=int(x/W*7);row=int(y/H*6)
   if (row,col) not in archive:archive[row,col]=(x,y)
   if shrink==1: isolated[row,col]=(xx.start,yy.start,xx.stop,yy.stop)
  if shrink==1:base=lab
 keys=list(archive);F=np.asarray([feat(r,c) for r,c in keys]);xy=np.asarray([archive[key] for key in keys]);coef=np.linalg.lstsq(F,xy,rcond=None)[0]
 residuals=np.sqrt(np.sum((xy-F@coef)**2,axis=1));print('grid',case,len(keys),len(isolated),max(residuals))
 calendar_rows=calendar.Calendar(calendar.SUNDAY).monthdayscalendar(1896,month)
 while len(calendar_rows)<6:calendar_rows.append([0]*7)
 possibles=[(r,c) for r,c in isolated if not calendar_rows[r][c]]
 if case==6:possibles=[(r,c) for r,c in possibles if r==0]
 assert possibles,(case,'no solid blank')
 rr,cc=min(possibles,key=lambda rc:(abs(rc[1]-3),rc[0])); l,t,ri,bo=isolated[rr,cc];cell=base[t:bo,l:ri];j=np.bincount(cell.ravel())[1:].argmax()+1;blank=ndimage.binary_fill_holes(cell==j)
 # The outer body is a surviving original empty logotype. Retain its native curved corners.
 pad=4;template=np.pad(blank,pad); bh,bw=template.shape
 model_angle=math.degrees(math.atan2(coef[1,1],coef[1,0]))
 template_name=f'no-{case}-blank.png';Image.fromarray(np.uint8(~template)*255).convert('1').save(samples/template_name)
 data=[];draw.text((si*367+6,4),f'No. {case}, {month}/1896',fill='black')
 for r in range(6):
  for c in range(7):
   x,y=archive.get((r,c),np.array(feat(r,c))@coef);cw=round((coef[1,0]+coef[3,0]*r+coef[4,0]*2*c)*.992);ch=round((coef[2,1]+coef[3,1]*c+coef[5,1]*2*r)*.992)
   l,t=round(x-cw/2),round(y-ch/2);ri,bo=l+cw,t+ch
   original=(local[t:bo,l:ri]>=143); seg,n=ndimage.label(original);areas=np.bincount(seg.ravel());open_ids=set(seg[0])|set(seg[-1])|set(seg[:,0])|set(seg[:,-1])|{0}
   kept=[i for i in range(1,n+1) if i not in open_ids and areas[i]>=20]
   white=np.isin(seg,kept);mask=Image.fromarray(np.uint8(white)*255); rect=mask.getbbox()
   day=calendar_rows[r][c];dotblank=case==6 and day==0 and r>=4
   if not day and not dotblank:kept=[];white.fill(False);rect=None
   assert rect or not day,(case,r,c,day)
   # Align the original white numeral to the measured centre of its own block, at native scale.
   canvas=np.copy(template);top=(bh-ch)//2;left=(bw-cw)//2
   yy,xx=np.nonzero(white);xx=xx+left;yy=yy+top;valid=(xx>=0)&(yy>=0)&(xx<bw)&(yy<bh);assert np.all(valid)
   canvas[yy,xx]=False
   method='registered blank body with original numeral'
   if (r,c) in isolated:
    left0,top0,right0,bottom0=isolated[r,c]
    ids=base[top0:bottom0,left0:right0];j=np.bincount(ids.ravel())[1:].argmax()+1
    body=ndimage.binary_fill_holes(ids==j)
    segment,_=ndimage.label((~ink[top0:bottom0,left0:right0])&body)
    areas=np.bincount(segment.ravel());areas[0]=0
    counters=areas[segment]>=20
    canvas=np.pad(body&(~counters if day or dotblank else True),4)
    method='complete isolated source body'
   produced=Image.fromarray(np.uint8(~canvas)*255);rotated=produced.rotate(model_angle,Image.Resampling.BICUBIC,expand=True,fillcolor=255).point(lambda v:0 if v<128 else 255)
   fn=f'no-{case}-r{r+1}c{c+1}.png';rotated.convert('1').save(samples/fn)
   thumb=rotated.copy();thumb.thumbnail((47,68));X=si*367+c*51+4;Y=37+r*98;out.paste(thumb,(X,Y));draw.text((X,Y+68),str(day or ('dots' if dotblank else 'blank')),fill='black')
   data.append(dict(row=r+1,column=c+1,day=day or None,body_method=method,dotted_blank=dotblank,original_cell=[l+bbox[0],t+bbox[1],ri+bbox[0],bo+bbox[1]],white_ink_extent=rect,white_islands=len(kept),registered_file=fn,model_center_source=('isolated block' if (r,c) in archive else 'fitted row and column')))
 allsets[case]=dict(month=month,blank_original=[isolated[rr,cc][0]+bbox[0],isolated[rr,cc][1]+bbox[1],isolated[rr,cc][2]+bbox[0],isolated[rr,cc][3]+bbox[1]],model=coef.tolist(),measured_ccw_degrees=model_angle,independent_block_centres=len(keys),max_center_residual_px=max(residuals),cells=data)
out.save(h/'dates-proof.png');write(h/'dates.json',dict(native_sha256=hashlib.sha256(args.source.read_bytes()).hexdigest(),printed_page=594,pdf_part=27,pdf_page=1,series=allsets))
