"""Rectify the p. 16 frame from its four observed rule intersections."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw


HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent/'reference/atf-collective-1896-p16.jpg'
READING_FRAME = ((297,225),(1676,214),(1688,2243),(303,2254))
READING_SIZE = (1776, 2450)


def rectify(original):
    # The original spans nearly a full leaf. Average opposing native frame
    # dimensions to keep the same rectangle after correcting the page skew.
    source = np.array(READING_FRAME)*np.array(original.size)/np.array(READING_SIZE)
    width = round((np.linalg.norm(source[1]-source[0])+np.linalg.norm(source[2]-source[3]))/2)
    height = round((np.linalg.norm(source[3]-source[0])+np.linalg.norm(source[2]-source[1]))/2)
    margin = 155
    target = [(margin,margin),(margin+width,margin),
              (margin+width,margin+height),(margin,margin+height)]
    matrix, values = [], []
    for (x,y),(a,b) in zip(target, source, strict=True):
        matrix.extend(([x,y,1,0,0,0,-x*a,-y*a],[0,0,0,x,y,1,-x*b,-y*b]))
        values.extend((a,b))
    perspective = np.linalg.solve(matrix, values)
    result = original.convert('L').transform(
        (width+2*margin,height+2*margin), Image.Transform.PERSPECTIVE, tuple(perspective),
        resample=Image.Resampling.BICUBIC, fillcolor=255,
    )
    draw = ImageDraw.Draw(result)
    inset = 41
    # Remove the original setting inside the ruled perimeter. The retained
    # native ring, dot and rule bands remain intact through the alignment.
    draw.rectangle((margin+inset,margin+inset,margin+width-inset,margin+height-inset),fill=255)
    return result


if __name__ == '__main__':
    with Image.open(SOURCE) as original:
        full = rectify(original)
    from scipy import ndimage
    labels, _ = ndimage.label(np.asarray(full)<110)
    area = np.bincount(labels.ravel())
    area[0] = 0
    measured = Image.fromarray(np.where(labels==area.argmax(),0,255).astype(np.uint8))
    measured.save(HERE.parent/'reference/rectified-circle-and-dot-frame.png',optimize=False)
