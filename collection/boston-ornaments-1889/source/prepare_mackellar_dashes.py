"""Level individual 1892 impressions while keeping the photographed ink densities."""
import numpy as np
from PIL import Image
from scipy import ndimage
def registered(source,box,reverse,paper_spots=()):
    raw=source.crop(box).convert('L').transpose(Image.Transpose.ROTATE_270);a=np.array(raw,dtype=float);h,w=a.shape
    paper=ndimage.gaussian_filter1d(np.percentile(a,92,axis=0),max(3,w/130))
    ink=np.maximum(paper[None,:]-a,0);xx=[];yy=[]
    for x in list(range(int(w*.11),int(w*.23),2))+list(range(int(w*.77),int(w*.90),2)):
        ys=np.where(ink[:,x]>max(22,ink[:,x].max()*.46))[0]
        if len(ys) and abs(np.median(ys)-h/2)<h*.35:xx.append(x);yy.append(np.median(ys))
    m=np.clip(np.polyfit(xx,yy,1)[0],-.035,.035);grid=np.indices(a.shape,dtype=float);grid[0]+=m*(grid[1]-w/2)
    level=ndimage.map_coordinates(ink,grid,order=1,mode='constant',cval=0)
    level=ndimage.zoom(level,3,order=2)
    top=np.percentile(level,99.65)
    maxima=ndimage.gaussian_filter1d(ndimage.maximum_filter1d(level.max(axis=0),size=23),5)
    # Lower exposure at a fine tip can erase a whole hairline under a single page threshold.
    x=np.linspace(0,1,level.shape[1]);ends=np.clip((np.abs(x-.5)-.28)/.12,0,1)
    normalization=(1-ends)*top+ends*np.clip(maxima,48,top)
    level=np.clip((level-9)*255/np.maximum(25,normalization[None,:]-9),0,255)
    mask=level>42;lab,n=ndimage.label(mask,np.ones((3,3)))
    sizes=np.bincount(lab.ravel());allowed=sizes>=10;allowed[0]=False;sil=allowed[lab]
    # Only tonal marks adjoining verified native ink belong to the illustration.
    gate=ndimage.binary_dilation(sil,iterations=2);level*=gate
    y,x=np.where(gate);result=Image.fromarray(np.pad(np.uint8(255-level[y.min():y.max()+1,x.min():x.max()+1]),((10,10),(10,10)),constant_values=255))
    result=result.rotate(180) if reverse else result
    if paper_spots:
        for x0,y0,x1,y1 in paper_spots:
            result.paste(255,(round(x0*result.width),round(y0*result.height),round(x1*result.width),round(y1*result.height)))
        bounds=result.point(lambda value:255 if value<210 else 0).getbbox()
        from PIL import ImageOps
        result=ImageOps.expand(result.crop(bounds),border=10,fill=255)
    return result

if __name__ == '__main__':
    from pathlib import Path
    from hashlib import sha256
    import json
    root=Path(__file__).resolve().parents[1]
    def read(path): return json.loads((root/path).read_text())
    info=read('source/mackellar-brass-dash-impressions.json')
    src=read('font.json')['sources'][info['source_indexes']['1892']]
    assert sha256((root/src['file']).read_bytes()).hexdigest()==src['sha256']
    with Image.open(root/src['file']) as image:
        for row in info['impressions']:
            output=root/row['source_ref']
            registered(image,row['source_1892_box'],row['reverse'],row['paper_spots']).save(output)
            assert sha256(output.read_bytes()).hexdigest()==row['registered_sha256']
