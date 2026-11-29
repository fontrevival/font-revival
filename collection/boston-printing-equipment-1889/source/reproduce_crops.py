"""Verify equipment tracing crops against the retained native JP2 sources.

Run with Python 3.12 and requirements-display.txt as well as requirements.txt.
Usage: python collection/boston-printing-equipment-1889/source/reproduce_crops.py
"""
from hashlib import sha256
import io
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, maximum_filter

FAMILY = Path(__file__).resolve().parents[1]


def reproduce(crop, record, original_size):
    gray = np.asarray(crop.convert("L"), dtype=np.float32)
    background = gaussian_filter(maximum_filter(gray, size=97, mode="nearest"), sigma=16)
    background = np.maximum(background, np.percentile(gray, 96) - 3)
    normalized = Image.fromarray(np.uint8(np.minimum(255, np.rint(255 * gray / background))))
    width, height = original_size
    preview_width = 850
    preview_height = round(height * preview_width / width)
    x0, y0, _, _ = record["native_box"]
    drawing = ImageDraw.Draw(normalized)
    for polygon in record.get("erase_polygons", []):
        drawing.polygon([(round(x * width / preview_width) - x0,
                          round(y * height / preview_height) - y0)
                         for x, y in polygon], fill=255)
    if record.get("deskew_degrees"):
        normalized = normalized.rotate(record["deskew_degrees"], Image.Resampling.BICUBIC,
                                       expand=True, fillcolor=255)
    return normalized


def verify():
    doc = json.loads((FAMILY / "source/crops.json").read_text())
    page = None
    current_leaf = None
    for record in doc["records"]:
        leaf = record["archive_leaf"]
        if current_leaf != leaf:
            data = (FAMILY / f"reference/boston-1889-leaf-{leaf}.jp2").read_bytes()
            if sha256(data).hexdigest() != record["native_sha256"]:
                raise ValueError(f"Native page hash mismatch for archive leaf {leaf}")
            with Image.open(io.BytesIO(data)) as image:
                page = image.convert("RGB")
            current_leaf = leaf
        if record["native_sha256"] != sha256(data).hexdigest():
            raise ValueError(f"Inconsistent native page hash for {record['id']}")
        crop = reproduce(page.crop(record["native_box"]), record, page.size)
        prepared = FAMILY / record["output"]
        if sha256(prepared.read_bytes()).hexdigest() != record["sha256"]:
            raise ValueError(f"Prepared crop hash mismatch for {record['id']}")
        with Image.open(prepared) as stored:
            if crop.size != stored.size or crop.tobytes() != stored.convert("L").tobytes():
                raise ValueError(f"Native crop reproduction differs for {record['id']}")
    print(f"Verified {len(doc['records'])} prepared crops against the native JP2 leaves.")


if __name__ == "__main__":
    verify()
