"""Isolate the measured pair of concentric curves from a nested native plate."""

from hashlib import file_digest
from pathlib import Path
import json

import numpy as np
from PIL import Image
from scipy.ndimage import binary_dilation, binary_fill_holes, find_objects, label


def isolate(image, expected):
    for threshold in (145, 138, 153, 130, 162, 120, 170, 180):
        labels, _ = label(image < threshold, structure=np.ones((3, 3)))
        candidates = {}
        for idx, (y, x) in enumerate(find_objects(labels), 1):
            if x.stop-x.start < image.shape[1]*.65:
                continue
            candidates[idx] = (x.start,y.start,x.stop,y.stop)
        if len(candidates)<2:
            continue
        ids = [min(candidates,key=lambda idx:sum(abs(p-q) for p,q in zip(box,candidates[idx])))
               for box in expected]
        if len(set(ids))!=2:
            continue
        if any(max(abs(p-q) for p,q in zip(box,candidates[idx]))>7
               for box,idx in zip(expected,ids)):
            continue
        rings = [labels==idx for idx in ids]
        if not all(np.count_nonzero(binary_fill_holes(s)-s.astype(np.int8))>s.size*.35 for s in rings):
            continue
        ink = np.logical_or(*rings)
        return Image.fromarray(np.where(binary_dilation(ink),image,255).astype(np.uint8)),threshold
    raise ValueError(f"No separation of two complete measured source curves around {expected}.")


def prepare(family):
    recipe=json.loads((family/"source/round-witness-preparation.json").read_text())
    results=[]
    for row in recipe:
        path=family/row["source"]
        with path.open("rb") as file:
            assert file_digest(file,"sha256").hexdigest()==row["sha256"],path
        with Image.open(path) as source:
            crop=np.asarray(source.convert("L").crop(row["box"]))
        prepared,threshold=isolate(crop,row["rings"])
        if row["scale"]!=1:
            prepared=prepared.resize((prepared.width*row["scale"],prepared.height*row["scale"]),Image.Resampling.BICUBIC)
        prepared.save(family/row["prepared"])
        results.append(dict(row,threshold=threshold,prepared_box=[0,0,*prepared.size]))
    return results


if __name__ == "__main__":
    prepare(Path(__file__).resolve().parents[1])
