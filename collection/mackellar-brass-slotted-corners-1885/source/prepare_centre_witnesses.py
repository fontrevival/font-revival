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
        for region,boost in entry.get("ink_contrast_bands",[]):
            band=crop.crop(tuple(region)).point(lambda value:max(0,value-boost))
            crop.paste(band,tuple(region[:2]))
        for witness in entry.get("supplements",[]):
            path=family/witness["original"]
            with path.open("rb") as handle:
                assert file_digest(handle,"sha256").hexdigest()==witness["original_sha256"],path
            left,top,right,bottom=witness["destination_box"]
            with Image.open(path) as leaf:
                piece=leaf.convert("L").transform(
                    (right-left,bottom-top),Image.Transform.EXTENT,tuple(witness["native_box"]),
                    resample=Image.Resampling.BICUBIC,fillcolor=255)
            crop.paste(piece,(left,top))
        if "paper_white" in entry:
            white = entry["paper_white"]
            crop = crop.point([min(255, round(tone * 255 / white)) for tone in range(256)])
        adjusted=crop.rotate(entry["rotation"],resample=Image.Resampling.BICUBIC,expand=True,fillcolor=255)
        if entry.get("scale",1)>1:
            factor=entry["scale"]
            adjusted=adjusted.resize((adjusted.width*factor,adjusted.height*factor),Image.Resampling.BICUBIC)
        adjusted.save(family/entry["prepared"])


if __name__=="__main__":
    prepare(Path(__file__).resolve().parents[1])
