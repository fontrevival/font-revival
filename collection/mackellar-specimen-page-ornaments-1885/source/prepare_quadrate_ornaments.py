from pathlib import Path
from PIL import Image,ImageOps
import numpy as np
from scipy import ndimage
def isolate(source,box,angle,clear=(),gain=None):
    paper=source.crop(box).convert('L')
    a=np.asarray(paper,dtype=float)
    bg=np.percentile(a,94);ink=np.maximum(0,bg-a);top=np.percentile(ink,97.5)
    low=(5.5 if gain is None else gain)
    norm=np.clip((ink-low)/max(8,top-low),0,1)
    # Preserve the ink contours and open counters without printing the background paper.
    norm=ndimage.zoom(norm,6,order=3)
    im=Image.fromarray(np.uint8(255-255*np.clip(norm,0,1)))
    from PIL import ImageDraw
    dr=ImageDraw.Draw(im)
    for polygon in clear:
        dr.polygon([(round(x*6),round(y*6)) for x,y in polygon],fill=255)
    im=im.rotate(angle,resample=Image.Resampling.BICUBIC,expand=True,fillcolor=255)
    box2=im.point(lambda x:255 if x<185 else 0).getbbox()
    return ImageOps.expand(im.crop(box2),border=8,fill=255)

if __name__=='__main__':
    import json
    from hashlib import sha256
    root=Path(__file__).resolve().parents[1]
    for row in json.loads((root/'source/quadrate-ornaments.json').read_text()):
        image=Image.open(root/row['native_file'])
        output=root/row['registered_file']
        isolate(image,row['box'],row['angle'],gain=row['gain']).save(output)
        assert sha256(output.read_bytes()).hexdigest()==row['registered_sha256']
