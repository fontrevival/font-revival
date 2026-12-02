"""Derive level, monochrome masthead witnesses from the six original page images."""
from pathlib import Path
import json
import numpy as np
from scipy import ndimage
from PIL import Image, ImageFilter, ImageOps

def prepare(family):
    inventory = json.loads((family / "source/inventory.json").read_text())
    for page in inventory["pages"]:
        with Image.open(family / page["file"]) as raw:
            source = raw.convert("L")
        for row in (r for r in inventory["impressions"] if r["printed_page"] == page["printed_page"]):
            window = row["normalization_window"]
            pixels = np.array(source.crop(window))
            if row["normalize_columns"]:
                paper = np.percentile(pixels, 90, axis=0)
                paper = np.maximum(20, ndimage.gaussian_filter1d(paper, 3))
                pixels = np.uint8(np.minimum(255, pixels.astype(float) * 230 / paper))
            left, top, right, bottom = row["native_box"]
            crop = Image.fromarray(pixels[top-window[1]:bottom-window[1], left-window[0]:right-window[0]])
            crop = ImageOps.expand(crop, border=12, fill=255)
            angle = row["measured_ccw_degrees"]
            if angle:
                crop = crop.rotate(angle, Image.Resampling.BICUBIC, expand=True, fillcolor=255)
            ink = np.asarray(crop.filter(ImageFilter.GaussianBlur(.42))) < row["brightness_threshold"]
            labels, _ = ndimage.label(ink)
            sizes = np.bincount(labels.ravel())
            sizes[0] = 0
            for left, top, right, bottom in row.get("exclude_components", []):
                for ident in np.unique(labels[top:bottom, left:right]):
                    if not ident:
                        continue
                    yy, xx = np.nonzero(labels == ident)
                    if xx.min() >= left and xx.max() < right and yy.min() >= top and yy.max() < bottom:
                        sizes[ident] = 0
            ink = sizes[labels] >= 10
            # Tiny voids inside solid strokes are paper grain. Preserve genuine hairline counters.
            holes, _ = ndimage.label(~ink)
            areas = np.bincount(holes.ravel())
            areas[0] = ink.size
            mask = Image.fromarray(np.uint8(~(ink | (areas[holes] < 9))) * 255)
            output = family / row["prepared"]
            output.parent.mkdir(parents=True, exist_ok=True)
            mask.convert("1", dither=Image.Dither.NONE).save(output)

if __name__ == "__main__":
    prepare(Path(__file__).resolve().parents[1])
