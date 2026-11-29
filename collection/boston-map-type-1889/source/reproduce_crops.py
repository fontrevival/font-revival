"""Rebuild or verify the prepared Map Type letter crops."""
import argparse
import json
from pathlib import Path

from PIL import Image

parser = argparse.ArgumentParser()
parser.add_argument("--verify", action="store_true")
args = parser.parse_args()
family = Path(__file__).resolve().parents[1]
settings = json.loads((family / "source/measurements.json").read_text())
scale = settings["crop_sampling_scale"]
with Image.open(family / "reference/boston-1889-leaf-265.jp2") as native:
    source = native.convert("L")
for letter, box in settings["native_boxes"].items():
    dest = family / "reference/crops" / f"map-{letter}.png"
    native_crop = source.crop(box)
    width, height = native_crop.size
    image = native_crop.resize((width * scale, height * scale), Image.Resampling.BICUBIC)
    if args.verify:
        with Image.open(dest) as saved:
            if saved.size != image.size or saved.tobytes() != image.tobytes():
                raise SystemExit(f"Prepared crop differs for {letter}")
    else:
        dest.parent.mkdir(parents=True, exist_ok=True)
        image.save(dest)
print(f"{len(settings['native_boxes'])} prepared crops {'verified' if args.verify else 'written'}.")
