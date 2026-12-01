"""Recreate Cincinnati's plain, ornamented and second-ink initials from their registered native impressions."""
from pathlib import Path
import argparse,json
from PIL import Image, ImageChops, ImageOps
from trace_specimen import assemble,trace
def prepare_witnesses(family):
    source=family/'source'
    register=json.loads((source/'witnesses.json').read_text())
    images={}
    for row in register['selected']:
        filename=row['original_file']
        if filename not in images:
            with Image.open(family/filename) as page:
                images[filename]=page.convert('L')
        native=images[filename].crop(row['native_box'])
        level=native.rotate(row['ccw'],resample=Image.Resampling.BICUBIC,expand=True,fillcolor=255)
        target=family/row['level_file'];target.parent.mkdir(exist_ok=True,parents=True)
        level.save(target)
    for comparison in register.get('registered_pairs',[]):
        scale=3
        width,height=comparison['patent_canvas']
        result=Image.new('L',(scale*width,scale*height),255)
        for kind in ('plain','second'):
            witness=comparison[kind]
            sourcefile=register['original_files'][witness['source']]
            if sourcefile not in images:
                images[sourcefile]=Image.open(family/sourcefile).convert('L')
            crop=images[sourcefile].crop(witness['box']).rotate(witness['ccw'],resample=Image.Resampling.BICUBIC,expand=True,fillcolor=255)
            binary=crop.point(lambda v:0 if v<(154 if kind=='second' else 145) else 255)
            from trace_specimen import components
            pieces=components(binary,0)
            pieces=([max(pieces,key=len)] if kind=='plain' else [piece for piece in pieces if len(piece)>=7])
            clean=Image.new('L',binary.size,255)
            for piece in pieces:
                for xy in piece:clean.putpixel(xy,0)
            clean=clean.crop(ImageOps.invert(clean).getbbox())
            factor,dx,dy,aspect=comparison['plain_registration' if kind=='plain' else 'secondary_registration']
            w=round(170*clean.width/clean.height*factor*aspect*scale);height0=round(170*factor*scale)
            drawing=clean.resize((w,height0),Image.Resampling.LANCZOS)
            canvas=Image.new('L',result.size,255)
            canvas.paste(drawing,(round((result.width-w)/2+dx*scale),round((result.height-height0)/2+dy*scale)))
            result=ImageChops.darker(result,canvas)
        box=ImageOps.invert(result.point(lambda v:0 if v<155 else 255)).getbbox()
        result=ImageOps.expand(result.crop(box),border=5,fill=255)
        result.save(family/comparison['level_file'])
def build(family, output, potrace):
    prepare_witnesses(family)
    source=family/'source';recipe=json.loads((source/'tracing.json').read_text())
    companions=json.loads((source/'companions.json').read_text())
    def make(items):
        draws={}
        for key,entry in items.items():
            with Image.open(family/entry['file']) as witness:
                draws[key]=trace(witness.convert('L'),entry,potrace)
        return draws
    regular=make(recipe['glyphs'])
    regular.update(companions['glyphs'])
    assemble(family,regular,companions['aliases'],output,(source/'features.fea').read_text(),recipe['font_metrics'],make(recipe['historical_alternates']))
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True);parser.add_argument('--potrace',default='potrace')
    args=parser.parse_args();build(Path(__file__).resolve().parents[1],args.output,args.potrace)
