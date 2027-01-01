"""Recover the three comparison crops from the top left of the Bradford frame."""
from hashlib import sha256
import json
from pathlib import Path
from PIL import Image


def prepare(family):
    recipe = json.loads((family / "source/branch-frame.json").read_text())
    path = family / recipe["image"]
    assert sha256(path.read_bytes()).hexdigest() == recipe["sha256"]
    with Image.open(path) as page:
        grey = page.convert("L")
    low, high = recipe["levels"]
    lut = [min(255, max(0, round((i - low) * 255 / (high - low)))) for i in range(256)]
    for row in recipe["sorts"]:
        clip = grey.crop(row["box"])
        if row["quarter_turn"]:
            clip = clip.transpose(Image.Transpose.ROTATE_90)
        clip.point(lut).save(family / row["proof"])


if __name__ == "__main__":
    prepare(Path(__file__).resolve().parents[1])
