"""Assemble the Sloping Black CFF master from the fitted drawings and case inventory."""
import argparse
import json
from pathlib import Path

from trace_specimen import assemble


def prepare(family, output):
    source = family / "source"
    book = json.loads((source / "tracing.json").read_text())
    companions = json.loads((source / "companions.json").read_text())
    fitted = json.loads((source / "fine-strokes.json").read_text())
    main = {ch: fitted.pop(ch) for ch in book["glyphs"]}
    extra = {name: fitted.pop(name) for name in book["alternates"]}
    if fitted:
        raise ValueError(f"Unassigned drawings {list(fitted)}")
    assemble(family, main | companions["glyphs"], companions["aliases"], output,
             (source / "features.fea").read_text(), book["font_metrics"],
             extra_drawings=extra)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    prepare(Path(__file__).resolve().parents[1], args.output)
