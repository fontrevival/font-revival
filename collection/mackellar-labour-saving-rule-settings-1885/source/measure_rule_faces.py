"""Measure the engraved rule faces on each registered segment and join their actual centre lines."""
import numpy as np
from scipy import ndimage,signal
from PIL import Image,ImageDraw,ImageOps
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def intersection(a,u,b,v):return a+u*(cross(b-a,v)/cross(u,v))
def specs(n):
    def row(name,points,count=2,closed=False,window=.043):return (name,points,count,closed,window)
    def rect(name,box,count=2,window=.043):
        l,t,r,b=box;return row(name,[(l,t),(r,t),(r,b),(l,b)],count,True,window)
    def quads(name,p,count,window):
        return [row(name+'-'+str(i),[(1-x if i%2 else x,1-y if i//2 else y)for x,y in p],count,False,window) for i in range(4)]
    if n==104:
        out=quads('inner stepping rule',[(.404,.086),(.124,.086),(.124,.246)],1,.035)
        out+=quads('outer stepping rule',[(.356,.255),(.018,.255),(.018,.409)],1,.034)
        shape=[(.39,.197),(.504,.016),(.617,.199)]
        out+=[row('triangle cap',shape,1,False,.023),row('triangle foot',[(x,1-y)for x,y in shape],1,False,.024)]
        for i in range(27):
            y=.164+i*.02566;half=.026+.0323*(13-abs(13-i))
            bars=[[(.503-half,y),(.503+half,y)]]
            if abs(i-13)<=1:bars=[[(.503-half,y),(.359,y)],[(.645,y),(.503+half,y)]]
            out.extend(row('stripe '+str(i+1)+'-'+str(j),bar,1,False,.011)for j,bar in enumerate(bars))
        return out
    if n in (163,165,176):
        parts=[rect('outer',(0,0,1,1)),rect('inner',(.153,.115,.85,.885),window=.058)]
        if n==176:return parts+[rect('inner panel',(.337,.254,.667,.738),window=.063)]
        if n==163:upper=[(.30,.24),(.50,.411),(.70,.24)]
        else:upper=[(.30,.424),(.50,.247),(.70,.424)]
        return parts+[row('upper chevron',upper,window=.043),row('lower chevron',[(x,1-y)for x,y in upper],window=.043)]
    if n==117:
        # The two nested sets of interrupted corners surround fifteen graduated single rules.
        parts=[rect('outer',(0,0,1,1),1)]
        parts+=quads('first corners',[(.405,.091),(.073,.091),(.073,.43)],1,.038)
        parts+=quads('second corners',[(.38,.18),(.145,.18),(.145,.43)],1,.031)
        for i in range(15):
            y=.14+i*.051;half=min(.461,.03+.066*(7-abs(7-i)))
            parts.append(row('diamond rail '+str(i+1),[(.5-half,y),(.5+half,y)],1,False,.018))
        return parts
    if n in (159,180):
        parts=[rect('outer frame',(0,0,1,1),window=.035)]
        if n==159:
            parts.append(rect('inner frame',(.083,.115,.915,.885),window=.027))
            outer=[(.38,.19),(.171,.19),(.171,.45)]
            inner=[(.251,.393),(.428,.393),(.428,.19)]
            central=[(.495,.195),(.495,.496),(.205,.496)]
        else:
            outer=[(.402,.11),(.098,.11),(.098,.392)]
            inner=[(.179,.374),(.396,.374),(.396,.218)]
            central=[(.486,.10),(.486,.484),(.087,.484)]
        parts+=quads('outer broken corners',outer,2,.046 if n==180 else .034)
        parts+=quads('inner elbows',inner,2,.043 if n==180 else .027)
        parts+=quads('cross quadrant',central,2,.048 if n==180 else .033)
        return parts
    raise ValueError(n)
def profile_line(a,p,q,width,number,outward=0):
    v=q-p;length=np.linalg.norm(v);u=v/length;norm=np.array([-u[1],u[0]])
    sample=np.linspace(length*.17,length*.83,max(16,int(length*.39)))
    offsets=np.arange(-width,width+.1,.33)
    coords=p[None,None,:]+sample[None,:,None]*u+offsets[:,None,None]*norm
    intens=ndimage.map_coordinates(a,[coords[:,:,1],coords[:,:,0]],order=1,mode='constant')
    prof=np.median(intens,axis=1)*.62+intens.mean(1)*.38
    smooth=ndimage.gaussian_filter1d(prof,1.2)
    keys=signal.find_peaks(smooth,distance=7,prominence=.047)[0]
    if outward:
        # Central rules either meet or lie a hairline apart. Locate the primary
        # bar nearest this quadrant's guide, then its hairline on the outer side.
        coarse=[k for k in keys if smooth[k]>.88*max(smooth[keys])]
        anchor=min(coarse,key=lambda k:abs(offsets[k]))
        others=[k for k in keys if (offsets[k]-offsets[anchor])*outward>2.5]
        if others:keys=[anchor,min(others,key=lambda k:abs(offsets[k]-offsets[anchor]))]
    if len(keys)<number:raise ValueError(('peaks',p,q,number,[(round(offsets[k],1),round(smooth[k],2))for k in keys]))
    # Select complete peaks close to the visually registered guide. The number of
    # rails is read from the original plate independently of this measurement.
    keys=sorted(sorted(keys,key=lambda k:-smooth[k]/(1+.45*(abs(offsets[k])/width)**2))[:number])
    measured=[]
    for ix in keys:
        peak=smooth[ix];t=.50*peak;lo=hi=ix
        while lo>0 and smooth[lo-1]>t:lo-=1
        while hi+1<len(offsets)and smooth[hi+1]>t:hi+=1
        offset=np.average(offsets[lo:hi+1],weights=smooth[lo:hi+1])
        gauge=offsets[hi]-offsets[lo]+.33
        base=p+norm*offset
        # Fit both free terminals on the surviving impression. Joined terminals are
        # subsequently registered at their measured intersections.
        xs=np.arange(-max(5,int(length*.31)),length+max(5,int(length*.31))+1,.5)
        pp=base+xs[:,None]*u
        ink=ndimage.map_coordinates(a,[pp[:,1],pp[:,0]],order=1,mode='constant')
        ok=ndimage.binary_closing(ink>max(.12,.35*peak),structure=np.ones(7))
        ids=np.flatnonzero(np.diff(np.pad(ok.astype(int),1)))
        choices=[(l,r)for l,r in zip(ids[::2],ids[1::2]) if xs[l]<length*.52 and xs[r-1]>length*.48]
        if choices:
            l,r=max(choices,key=lambda pair:pair[1]-pair[0]);low=xs[l];high=xs[r-1]
        else:low=0;high=length
        measured.append(dict(u=u,norm=norm,start=base,low=float(low),high=float(high),gauge=float(gauge),strength=float(peak),offset=float(offset)))
    return measured
def outline(lines,isclosed):
    N=len(lines);polys=[]
    for i,L in enumerate(lines):
        ends=[]
        for endpoint,prev in [('low',i-1),('high',(i+1)%N)]:
            has_neighbor=isclosed or (i>0 if endpoint=='low' else i<N-1)
            if has_neighbor:
                T=lines[prev];point=intersection(L['start'],L['u'],T['start'],T['u'])
                left=intersection(L['start']+L['norm']*L['gauge']/2,L['u'],T['start']+T['norm']*T['gauge']/2,T['u'])
                right=intersection(L['start']-L['norm']*L['gauge']/2,L['u'],T['start']-T['norm']*T['gauge']/2,T['u'])
            else:
                point=L['start']+L['u']*L[endpoint]
                left=point+L['norm']*L['gauge']/2;right=point-L['norm']*L['gauge']/2
            ends.append((left,right))
        polys.append(np.around([ends[0][0],ends[1][0],ends[1][1],ends[0][1]],3).tolist())
    return polys
def measure(a,geometry,n):
    size=np.array([geometry['width'],geometry['height']]);pad=geometry['pad'];paths=[];logs=[]
    for name,guide,count,closed,window in specs(n):
        points=np.array(guide)*size+pad
        walk=list(zip(points,points[1:]))
        if closed:walk.append((points[-1],points[0]))
        outward=(1 if name[-1] in '03' else -1) if name.startswith('cross quadrant') else 0
        try:seg=[profile_line(a,p,q,min(size)*window,count,outward)for p,q in walk]
        except ValueError as e:raise ValueError((n,name,str(e)))
        for j in range(count):
            layer=[s[j].copy() for s in seg]
            if 'chevron' in name:
                start,end=layer[0],layer[-1]
                # Both open ends of each chevron sit on the same horizontal.
                # Averaging the two measured terminals removes the residual tilt.
                y=np.mean([start['start'][1]+start['low']*start['u'][1],end['start'][1]+end['high']*end['u'][1]])
                start['low']=(y-start['start'][1])/start['u'][1]
                end['high']=(y-end['start'][1])/end['u'][1]
            if len(layer)>1:
                # A metal rule of one weight retains its gauge over each mitred joint.
                median=np.median([l['gauge']for l in layer])
                for line in layer:line['gauge']=float(median)
            paths+=outline(layer,closed)
            logs.append(dict(name=name,rail=j+1,measurements=[{k:round(line[k],3) for k in ('gauge','strength','offset','low','high')}for line in layer]))
    return dict(rule_faces=logs,polygons=paths)
def raster(w,h,polygons):
    out=Image.new('L',(w,h),255);d=ImageDraw.Draw(out)
    for p in polygons:d.polygon([tuple(pt)for pt in p],fill=0)
    return out
