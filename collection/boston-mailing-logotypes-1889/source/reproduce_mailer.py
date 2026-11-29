"""Verify mailing-logotype crops and recreate the initial OpenType master."""
import argparse
from hashlib import sha256
import importlib
import json
from pathlib import Path
import sys

import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import binary_fill_holes, gaussian_filter, label, maximum_filter

FAMILY = Path(__file__).resolve().parents[1]


def prepare_photo(image, rotation, upsample=1):
    gray = np.asarray(image.convert("L"), dtype=np.float32)
    paper = gaussian_filter(maximum_filter(gray, size=97, mode="nearest"), sigma=16)
    paper = np.maximum(paper, np.percentile(gray, 96) - 3)
    prepared = Image.fromarray(np.uint8(np.minimum(255, np.rint(255 * gray / paper))))
    prepared = prepared.rotate(rotation, expand=True)
    if upsample != 1:
        prepared = prepared.resize((prepared.width*upsample, prepared.height*upsample), Image.Resampling.BICUBIC)
    return prepared


def verify_crops():
    page_register = json.loads((FAMILY / "source/crops.json").read_text())
    pages = {}
    for record in page_register["records"]:
        source = FAMILY / record["scan_file"]
        if source not in pages:
            if sha256(source.read_bytes()).hexdigest() != record["scan_sha256"]:
                raise ValueError(f"Native source hash differs for {record['scan_file']}")
            with Image.open(source) as scan:
                pages[source] = scan.convert("L")
        raw = prepare_photo(pages[source].crop(record["native_box"]), record["rotation_ccw"], record.get("upsample", 1))
        matched = FAMILY / record["crop_file"]
        if sha256(matched.read_bytes()).hexdigest() != record["crop_sha256"]:
            raise ValueError(f"Prepared image hash differs for {record['crop_file']}")
        with Image.open(matched) as crop:
            if raw.size != crop.size or raw.tobytes() != crop.convert("L").tobytes():
                raise ValueError(f"Prepared image could not be reproduced for {record['id']}")
    print(f"Verified {len(page_register['records'])} native-source crops.")



def prepare_ink(tracer, crop, recipe):
    mask = tracer.clean_crop(crop, recipe["photo"]).crop((4, 4, crop.width+4, crop.height+4))
    draw = ImageDraw.Draw(mask)
    for points, width, tone in recipe.get("strokes", []):
        draw.line([tuple(point) for point in points], width=width, fill=tone)
    limits = recipe.get("remove_small_voids")
    if limits:
        xmax, area_limit = limits
        ink = np.asarray(mask) < 128
        spaces, count = label(binary_fill_holes(ink) & ~ink)
        for n in range(1, count+1):
            yy, xx = np.nonzero(spaces == n)
            if len(xx) <= area_limit and int(xx.max()) < xmax:
                ink[yy, xx] = True
        mask = Image.fromarray(np.uint8(np.where(ink, 0, 255)))
    return mask


def assemble(output, potrace, repository):
    sys.path.insert(0, str(repository/"scripts"))
    tracer = importlib.import_module("trace_specimen")
    tracer.require_potrace(potrace)
    source = json.loads((FAMILY / "source/tracing.json").read_text())
    companions = json.loads((FAMILY / "source/companions.json").read_text())
    paths = dict(companions["glyphs"])
    for ch, entry in source["glyphs"].items():
        path = FAMILY / entry.get("trace_mask_file", entry["file"])
        if entry.get("mask_sha256") and sha256(path.read_bytes()).hexdigest() != entry["mask_sha256"]:
            raise ValueError(f"Review mask hash differs for {path.name}")
        with Image.open(path) as crop:
            raster = crop.convert("L")
        if entry.get("ink_recipe"):
            with Image.open(FAMILY/entry["file"]) as raw:
                regenerated = prepare_ink(tracer, raw.convert("L"), entry["ink_recipe"])
            if regenerated.size != raster.size or regenerated.tobytes() != raster.tobytes():
                raise ValueError(f"Review ink preparation differs for {path.name}")
        paths[ch] = tracer.trace(raster, entry, potrace)
    tracer.assemble(FAMILY, paths, companions["aliases"], output, metrics=source["font_metrics"])
    print(f"Wrote {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--repository", type=Path, default=FAMILY.parents[1])
    parser.add_argument("--potrace", default="potrace")
    args = parser.parse_args()
    verify_crops()
    if args.output:
        assemble(args.output, args.potrace, args.repository)
