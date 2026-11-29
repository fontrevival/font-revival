"""Reproduce the prepared greyscale crop pixels from their native leaves."""
from argparse import ArgumentParser
from hashlib import sha256
import json
from math import hypot
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

FAMILY = Path(__file__).resolve().parents[1]

def paper_normalization(image, window, blur):
    paper = image.filter(ImageFilter.MaxFilter(window)).filter(ImageFilter.GaussianBlur(blur))
    corrected = bytes(min(255, int(pixel*255/max(1, background)))
                      for pixel, background in zip(image.tobytes(), paper.tobytes()))
    return Image.frombytes("L", image.size, corrected)

def prepare(page, recipe):
    image = page.crop(recipe["box"])
    if "stock_trim" in recipe:
        image = image.crop(recipe["stock_trim"])
        image = paper_normalization(image, 27, 6)
    elif "annulus_preview_center" in recipe:
        image = paper_normalization(image, 31, 7)
        cx, cy = recipe["annulus_preview_center"]
        inner, outer = recipe["annulus_preview_radii"]
        preview_width, preview_height = recipe["annulus_preview_size"]
        sx, sy = image.width/preview_width, image.height/preview_height
        mask = Image.new("L", image.size)
        px = mask.load()
        for y in range(image.height):
            for x in range(image.width):
                u, v = x/sx, y/sy
                if inner < hypot(u-cx, v-cy) < outer and not any(
                    left < u < right and top < v < bottom
                    for left, top, right, bottom in recipe["excluded_caption_rectangles"]):
                    px[x, y] = 255
        for x0, y0, x1, y1 in recipe["excluded_native_rectangles"]:
            mask.paste(0, (x0,y0,x1,y1))
        image = Image.composite(image, Image.new("L",image.size,255),mask)
    else:
        image = paper_normalization(image, 25, 6)
        painter = ImageDraw.Draw(image)
        for rect in recipe.get("erase", []):
            painter.rectangle(rect, fill=255)
    if recipe["angle"]:
        image = image.rotate(recipe["angle"], resample=Image.Resampling.BICUBIC,
                             expand=True, fillcolor=255)
    if "stock_rotation_box" in recipe:
        image = image.crop(recipe["stock_rotation_box"])
    scale = recipe["resample"]
    if scale != 1:
        image = image.resize((image.width*scale,image.height*scale), Image.Resampling.BILINEAR)
    return image

def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Optional separate folder for reproduced PNGs.")
    args = parser.parse_args()
    if args.output:
        args.output.mkdir(parents=True, exist_ok=True)
    data = json.loads((FAMILY/"source/crop-settings.json").read_text())
    pages = {}
    for recipe in data["crops"]:
        if recipe["source"] not in pages:
            with Image.open(FAMILY/recipe["source"]) as source:
                pages[recipe["source"]] = source.convert("L")
        result = prepare(pages[recipe["source"]], recipe)
        original = FAMILY/recipe["output"]
        expected = Image.open(original).convert("L")
        if (sha256(original.read_bytes()).hexdigest() != recipe["sha256"]
            or result.size != expected.size or result.tobytes() != expected.tobytes()):
            raise ValueError(f"{recipe['id']}: prepared crop differs from the recorded native derivation.")
        if args.output:
            result.save(args.output/original.name)
    print(f"Reproduced {len(data['crops'])} prepared crops from the retained native leaves.")

if __name__ == "__main__":
    main()
