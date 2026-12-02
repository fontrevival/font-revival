"""Extract paired historical impressions in a common upright frame."""
from pathlib import Path
from hashlib import sha256
from PIL import Image,ImageOps,ImageDraw
import numpy as np
from scipy import ndimage
def registered(im,row):
    if 'source_native_box' in row:
        row=dict(row,native_later=row['source_native_box'],earlier_native_from_later_xy=[1,0,0,0,1,0])
    x,y,X,Y=row['native_later'];scale=row['sampling_scale']
    A,B,C,D,E,F=row['earlier_native_from_later_xy'] if row['primary_year']==1878 else (1,0,0,0,1,0)
    width,height=round((X-x)*scale),round((Y-y)*scale)
    inverse=(A/scale,B/scale,A*x+B*y+C,D/scale,E/scale,D*x+E*y+F)
    gray=im.convert('L').transform((width,height),Image.Transform.AFFINE,inverse,Image.Resampling.BICUBIC,fillcolor=255)
    # Correct slow variations in the paper with its brightest surrounding samples.
    small=gray.resize((max(2,width//7),max(2,height//7)),Image.Resampling.BOX)
    paper=Image.fromarray(ndimage.percentile_filter(np.asarray(small),94,size=21)).resize(gray.size,Image.Resampling.BICUBIC)
    native=np.asarray(gray,float);white=np.maximum(np.asarray(paper,float),185.)
    ink=np.maximum(0,white-native-row['paper_floor'])
    corrected=np.uint8(np.clip(255-ink*row['contrast_gain'],0,255))
    out=Image.fromarray(corrected)
    for polygon in row.get('exclude',[]):
        ImageDraw.Draw(out).polygon([tuple(p) for p in polygon],fill=255)
    if angle:=row.get('deskew_degrees'):
        out=out.rotate(angle,Image.Resampling.BICUBIC,expand=True,fillcolor=255)
    return out.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if row.get('flip_horizontal') else out
if __name__=='__main__':
    import json
    root=Path(__file__).resolve().parents[1]
    for row in json.loads((root/'source/newspaper-impressions.json').read_text()):
        native=root/row['source_file']
        assert sha256(native.read_bytes()).hexdigest()==row['source_sha256']
        dest=root/row['registered_file'];registered(Image.open(native),row).save(dest)
        assert sha256(dest.read_bytes()).hexdigest()==row['registered_sha256']
