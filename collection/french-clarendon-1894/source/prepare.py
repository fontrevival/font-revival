"""Assemble the French Clarendon master from the fitted drawings and case inventory."""
import argparse
import json
from pathlib import Path

from trace_specimen import assemble


def prepare(family, output):
    source = family / "source"
    book = json.loads((source / "tracing.json").read_text())
    companions = json.loads((source / "companions.json").read_text())
    fitted = json.loads((source / "outlines.json").read_text())
    main = {ch: fitted.pop(ch) for ch in book["glyphs"]}
    extra = {name: fitted.pop(name) for name in book["alternates"]}
    if fitted:
        raise ValueError(f"Unassigned drawings {list(fitted)}")
    # Keep the original glyph indices. The ampersand follows the space.
    ampersand = main.pop("&")
    main.update(companions["glyphs"])
    main["&"] = ampersand
    assemble(family, main, companions["aliases"], output,
             (source / "features.fea").read_text(), book["font_metrics"],
             extra_drawings=extra)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    prepare(Path(__file__).resolve().parents[1], args.output)
