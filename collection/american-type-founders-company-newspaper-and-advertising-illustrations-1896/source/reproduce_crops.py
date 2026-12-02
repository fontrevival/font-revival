"""Regenerate the aligned source crops from the intact historical PDF images."""
import hashlib,json,sys
from pathlib import Path
from PIL import Image,ImageDraw
def digest(p):
 with p.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
def get(record,family):
 page=family/record['native_file']
 assert digest(page)==record['native_sha256']
 with Image.open(page) as image:
  gray=image.convert('L')
  if record['reading_rotation']:gray=gray.rotate(record['reading_rotation'],expand=True)
  crop=gray.crop(record['reading_box'])
 draw=ImageDraw.Draw(crop)
 for area in record['exclusions']:draw.rectangle(area,fill=255)
 return crop.rotate(record['alignment_ccw_degrees'],resample=Image.Resampling.BICUBIC,expand=True,fillcolor=255)
def run(family,verify=False):
 for rec in json.loads((family/'source/impression-register.json').read_text())['impressions']:
  out=family/rec['aligned_file'];im=get(rec,family)
  if verify:
   with Image.open(out) as ref:assert ref.size==im.size and ref.convert('L').tobytes()==im.tobytes(),rec['id']
  else:im.save(out)
if __name__=='__main__':run(Path(__file__).resolve().parents[1],True)
