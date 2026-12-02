"""Regenerate registered originals from the archived 1878 plate."""
from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage
def normalize(original,row):
 im=original.convert('L').crop(row['native_box'])
 # The paper is locally brighter than any thin engraved line. Recover the paper tone
 # on a reduced image so that a dense hatching patch does not set its own white point.
 low=im.resize((max(1,im.width//8),max(1,im.height//8)),Image.Resampling.BOX)
 bg=ndimage.percentile_filter(np.asarray(low),91,size=19)
 paper=Image.fromarray(bg).resize(im.size,Image.Resampling.BICUBIC)
 a=np.asarray(im,float);p=np.asarray(paper,float)
 cleaned=Image.fromarray(np.uint8(np.clip(255-(p-a-3)*1.46,0,255)))
 # Expand exclusions to complete printed letters while retaining the surrounding
 # unconnected engraved contour even when a typeset letter approaches the edge.
 mask=Image.new('1',im.size,0)
 for pts in row['copy_exclusion_polygons']:ImageDraw.Draw(mask).polygon([tuple(v) for v in pts],fill=1)
 gray=np.asarray(cleaned);mm=np.asarray(mask)
 ink=gray<214
 labels,n=ndimage.label(ink,structure=np.ones((3,3),dtype=np.uint8))
 areas=np.bincount(labels.ravel(),minlength=n+1)
 portions=np.bincount(labels[mm].ravel(),minlength=n+1)
 take=portions>=np.maximum(1,areas*.64);take[0]=False
 discard=ndimage.binary_dilation(take[labels],iterations=4)
 cleaned=Image.fromarray(np.where(discard,255,gray).astype('uint8'))
 return cleaned

if __name__=='__main__':
 root=Path(__file__).resolve().parents[1]
 im=Image.open(root/'reference/mackellar-1878-p796-n705.jp2')
 for row in json.loads((root/'source/inventory.json').read_text())['stock']:
  out=root/row['registered']
  normalize(im,row).save(out)
  assert sha256(out.read_bytes()).hexdigest()==row['registered_sha256']
