"""Recreate the tracing sheet from the registered original impressions."""
import json
from pathlib import Path
from PIL import Image

def render(family):
    source = family / "source"
    record = json.loads((source / "witnesses.json").read_text())
    pages = {key: Image.open(family / path).convert("L") for key, path in record["images"].items()}
    sheet = Image.new("L", tuple(record["sheet_size"]), 255)
    for letter, choice in record["selected"].items():
        key = choice["witness"]
        row = record["witnesses"][key][letter]
        chip = pages[key].crop(row["box"]).rotate(
            row["degree_counterclockwise"], Image.Resampling.BICUBIC,
            expand=True, fillcolor=224 if key == "msj" else 255,
        ).crop(row["rotated_ink"])
        sheet.paste(chip, tuple(choice["sheet_origin"]))
    sheet.save(family / "reference" / "registered-impressions.png")

if __name__ == "__main__":
    render(Path(__file__).resolve().parent.parent)
