"""Square local brass-rule axes against the white page background."""

from hashlib import file_digest
import json
from pathlib import Path

from PIL import Image, ImageDraw


def prepare(family):
    recipe=json.loads((family/"source/centre-witness-preparation.json").read_text())
    for entry in recipe:
        path=family/entry["original"]
        with path.open("rb") as handle:
            digest=file_digest(handle,"sha256").hexdigest()
        assert digest==entry["original_sha256"],path
        with Image.open(path) as leaf:
            crop=leaf.convert("L").crop(tuple(entry["native_box"]))
        draw=ImageDraw.Draw(crop)
        for exclusion in entry.get("exclude",[]):
            draw.rectangle(exclusion,fill=255)
        adjusted=crop.rotate(entry["rotation"],resample=Image.Resampling.BICUBIC,expand=True,fillcolor=255)
        adjusted.save(family/entry["prepared"])


if __name__=="__main__":
    prepare(Path(__file__).resolve().parents[1])
