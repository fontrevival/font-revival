"""Prepare the pale frontispiece corner and isolate the foliate ending from the two brass rules."""
from collections import deque
from pathlib import Path
from PIL import Image, ImageChops, ImageFilter, ImageOps, ImageDraw
import json

def box_for(image, locator_width, bounds):
    scale = image.width / locator_width
    return [round(v * scale) for v in bounds]

def frame(original):
    page = original.convert('L').rotate(270, expand=True)
    region = page.crop(box_for(page, 950, (65,89,185,211)))
    smooth = region.filter(ImageFilter.GaussianBlur(.75))
    background = smooth.filter(ImageFilter.MinFilter(17)).filter(ImageFilter.GaussianBlur(1.7))
    local_light = ImageChops.subtract(smooth, background)
    result = local_light.point(lambda v: max(0,min(255,round((20-v)*255/15))))
    w,h=result.size
    ImageDraw.Draw(result).rectangle((round(w*.76),round(h*.54),w,h),fill=255)
    return result.rotate(-.36,resample=Image.Resampling.BICUBIC,expand=True,fillcolor=255)

def tail(original, edition):
    page=original.convert('L')
    limits = (331,831,477,931) if edition==1885 else (323,839,469,942)
    crop=ImageOps.autocontrast(page.crop(box_for(page,804,limits)),cutoff=(.15,.40))
    w,h=crop.size
    mask=crop.point(lambda x:255 if x<161 else 0)
    pixels=bytearray(mask.tobytes())
    keep=bytearray(len(pixels))
    for first,v in enumerate(pixels):
        if not v:continue
        stack=deque([first]);pixels[first]=0;points=[]
        while stack:
            i=stack.pop();points.append(i);x=i%w;y=i//w
            for yy in range(max(0,y-1),min(h,y+2)):
                for xx in range(max(0,x-1),min(w,x+2)):
                    j=yy*w+xx
                    if pixels[j]:pixels[j]=0;stack.append(j)
        if len(points)<3:continue
        l=min(i%w for i in points);r=max(i%w for i in points);t=min(i//w for i in points);b=max(i//w for i in points)
        # The rule sides enter at the top edge. The central type and two braces are inside the V.
        if t<2 or t>.98*h or (.30*w<(l+r)/2<.69*w and b<.37*h):continue
        for i in points:keep[i]=255
    include=Image.frombytes('L',(w,h),bytes(keep)).filter(ImageFilter.MaxFilter(3))
    out=Image.new('L',(w,h),255);out.paste(crop,mask=include)
    return out

def main():
    family=Path(__file__).resolve().parent.parent
    refs=family/'reference'
    with Image.open(refs/'mackellar-eleventh-book-1878-n0008.jp2')as source:frame(source).save(refs/'1878-frontispiece-corner.png')
    with Image.open(refs/'mackellar-eleventh-book-1885-n0039.jp2')as source:tail(source,1885).save(refs/'1885-brace-plate-tail.png')
if __name__=='__main__':main()
