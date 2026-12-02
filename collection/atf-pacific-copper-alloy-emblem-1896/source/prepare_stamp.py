"""Separate the black copper-alloy stamp from its woven blue binding."""
from pathlib import Path
from PIL import Image, ImageFilter

family = Path(__file__).resolve().parents[1]
with Image.open(family/'reference/pacific-coast-blue-book-1896-back-n636.jp2') as original:
    blue = original.getchannel('B').resize((928,1602), Image.Resampling.LANCZOS)
    blue.filter(ImageFilter.GaussianBlur(.85)).point(lambda v: min(255,3*v)).save(
        family/'reference/copper-alloy-blue.png')
