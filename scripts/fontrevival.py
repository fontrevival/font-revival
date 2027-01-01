#!/usr/bin/env python3
"""One source and one build pipeline for every Font Revival family."""

from __future__ import annotations

import argparse
import copy
import hashlib
import html
import io
import json
import math
import re
import shutil
import sys
import tempfile
import unicodedata
import zipfile
import zlib
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from statistics import median

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.basePen import BasePen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates, flagOnCurve
from fontTools.ttLib.tables.otBase import USE_HARFBUZZ_REPACKER
from fontTools.ttLib.tables.ttProgram import Program
from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont as PDFont, shapeFragWord
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
# PDF shaping uses HarfBuzz. Keep the original FontTools table serializer
# for both downloadable fonts and browser subsets regardless of its presence.
FONT_CONFIG = {USE_HARFBUZZ_REPACKER: False}
EPOCH = 3850070400  # 2026-01-01 UTC in OpenType's 1904 epoch; fixed for builds.
COPYRIGHT_HOLDER = "Harold Lehmann"
COPYRIGHT_NOTICE = f"Copyright (c) 2026 {COPYRIGHT_HOLDER}"
FONT_LICENSE = "MIT OR OFL-1.1"
FONT_LICENSE_URL = "https://font-revival.com/FONT-LICENSES.txt"
LICENSE_FILES = ("LICENSE", "OFL.txt", "FONT-LICENSES.txt")
PAPER, INK, ACCENT = "#f4f0e7", "#24251f", "#a5422c"
# FreeType before 2.14 stores outline point counts in a signed short. Keep
# downloadable fonts compatible with those renderers, not just the file format.
MAX_RENDERER_POINTS = 32767
MAX_TRUETYPE_POINTS = MAX_RENDERER_POINTS - 4  # Metrics use four phantom points.
MAX_CFF_PROGRAM_BYTES = 65535
SLUG = re.compile(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*\Z")


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def font_license_text():
    """Keep the choice, scope and both unmodified license texts in each font."""
    return "\n\n".join((ROOT / name).read_text().strip()
                       for name in ("FONT-LICENSES.txt", "LICENSE", "OFL.txt"))


def font_license_readme():
    return ("The fonts and editable font source data are available under your choice of "
            "the [MIT License](LICENSE) or [SIL Open Font License 1.1](OFL.txt) "
            "(`MIT OR OFL-1.1`), with no Reserved Font Names. "
            "See [font licensing](FONT-LICENSES.txt) for the scope and notices. "
            "Other original project files, including standalone artwork, code and "
            "documentation, use MIT.")


def family_dir(slug):
    if not SLUG.fullmatch(slug):
        raise ValueError("Use a lowercase family ID such as nero-1888.")
    path = ROOT / "collection" / slug
    if path.is_symlink():
        raise ValueError("Family directories must not be symbolic links.")
    return path


def families(slug=None):
    if isinstance(slug, (list, tuple)):
        return [path for item in dict.fromkeys(slug) for path in families(item)]
    if slug:
        paths = [family_dir(slug)]
    else:
        paths = sorted((ROOT / "collection").glob("*"))
    paths = [p for p in paths if p.is_dir()]
    if not paths:
        raise ValueError("No font families found.")
    return paths


def metadata(path, *, source_exists=Path.is_file):
    m = json.loads((path / "font.json").read_text())
    for key in ("id", "name", "style", "version", "description", "designer", "foundry", "sample_text"):
        if not isinstance(m.get(key), str) or not m[key].strip() or "TODO" in m[key]:
            raise ValueError(f"{path.name}: fill in {key} in font.json.")
    if m["id"] != path.name or not SLUG.fullmatch(m["id"]):
        raise ValueError(f"{path}: font.json id must match its directory.")
    if m.get("schema_version") != 1 or m.get("license") != FONT_LICENSE:
        raise ValueError(f"{path.name}: schema_version must be 1 and license {FONT_LICENSE}.")
    if m.get("copyright") != COPYRIGHT_NOTICE:
        raise ValueError(f"{path.name}: copyright must be {COPYRIGHT_NOTICE}.")
    if m["style"] != "Regular":
        raise ValueError("The current collection format supports one Regular style per family.")
    if any(ch in m["name"] for ch in ('"', '\\', '\n', '\r')):
        raise ValueError("Family names must not contain quotes, backslashes or line breaks.")
    if not re.fullmatch(r"\d+\.\d{3}", m["version"]):
        raise ValueError("Font versions use three decimals, for example 1.001.")
    if not isinstance(m.get("year"), int) or not 1000 <= m["year"] <= 2100:
        raise ValueError("Set the historical publication year.")
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9-]{1,62}", m.get("postscript_name", "")):
        raise ValueError("Set a PostScript name using ASCII letters, numbers and hyphens.")
    if not m.get("sources"):
        raise ValueError("At least one documented historical source is required.")
    for source in m["sources"]:
        for key in ("title", "url", "rights", "rights_url"):
            if not source.get(key) or "TODO" in source[key]:
                raise ValueError(f"{path.name}: complete source {key}.")
        for key in ("url", "rights_url"):
            if not source[key].startswith("https://"):
                raise ValueError("Source links must use HTTPS.")
        if source.get("file"):
            ref = path / source["file"]
            if not ref.resolve().is_relative_to((path / "reference").resolve()) or not source_exists(ref):
                raise ValueError(f"Missing reference or invalid reference path: {ref}")
    for key in ("observed", "reconstructed"):
        if not m.get(key) or "TODO" in m[key]:
            raise ValueError(f"{path.name}: document {key} character forms.")
    if not (path / "CHANGELOG.md").is_file():
        raise ValueError(f"{path.name}: CHANGELOG.md is required.")
    if m.get("kind", "typeface") not in ("typeface", "icons"):
        raise ValueError("font.json kind must be typeface or icons.")
    if not isinstance(m.get("preserve_truetype_origins", False), bool):
        raise ValueError("preserve_truetype_origins must be a boolean.")
    if not isinstance(m.get("preserve_engraved_rules", False), bool):
        raise ValueError("preserve_engraved_rules must be a boolean.")
    if m.get("kind") == "icons":
        validate_icon_metadata(path, m, source_exists=source_exists)
    if "character_set" in m:
        characters = m["character_set"]
        if (m.get("kind") == "icons" or not isinstance(characters, str)
                or " " not in characters or not characters.strip()
                or len(set(characters)) != len(characters)
                or any(ord(ch) < 32 or 0x7f <= ord(ch) < 0xa0
                       or 0xd800 <= ord(ch) <= 0xdfff for ch in characters)):
            raise ValueError("character_set must list unique printable text characters including space.")
        if not isinstance(m.get("character_set_notes"), str) or not m["character_set_notes"].strip():
            raise ValueError("Document limited character coverage in character_set_notes.")
    return m


def validate_text_coverage(m, cmap):
    """Default to Basic Latin; explicitly limited revivals promise an exact set."""
    if "character_set" in m:
        if set(cmap) != {ord(ch) for ch in m["character_set"]}:
            raise ValueError("text coverage differs from the declared character_set.")
    elif not set(range(32, 127)).issubset(cmap):
        raise ValueError("missing printable Basic Latin characters.")


def validate_icon_metadata(path, m, *, source_exists=Path.is_file):
    icons = m.get("icons")
    if not isinstance(icons, list) or not icons:
        raise ValueError("Icon collections need a nonempty icons list.")
    if type(m.get("proof_specimen_labels", False)) is not bool:
        raise ValueError("proof_specimen_labels must be a boolean.")
    if 'proof_sizes' in m:
        sizes = m['proof_sizes']
        if (not isinstance(sizes, list) or len(sizes) < 2 or
                any(type(s) is not int or not 1 <= s <= 192 for s in sizes) or
                sizes != sorted(set(sizes))):
            raise ValueError("Choose two or more increasing proof sizes from 1 to 192 points.")
    ids, codes, glyphs = set(), set(), set()
    recipe = json.loads((path / "source/tracing.json").read_text())
    for icon in icons:
        if not isinstance(icon.get("id"), str) or not SLUG.fullmatch(icon["id"]):
            raise ValueError("Icon IDs must be lowercase slugs.")
        cp = icon.get("codepoint", "")
        if not re.fullmatch(r"[E-F][0-9A-F]{3}", cp) or not 0xE000 <= int(cp, 16) <= 0xF8FF:
            raise ValueError("Icon codepoints must be BMP Private Use, E000 through F8FF.")
        if icon.get("glyph") != f"uni{cp}":
            raise ValueError("Icon glyph must match its stable Private Use codepoint.")
        if icon["id"] in ids or cp in codes or icon["glyph"] in glyphs:
            raise ValueError("Duplicate icon ID, codepoint or glyph.")
        ids.add(icon["id"]); codes.add(cp); glyphs.add(icon["glyph"])
        for key in ("name", "specimen_number"):
            if not isinstance(icon.get(key), str) or not icon[key].strip():
                raise ValueError(f"Icon needs {key}.")
        if "printed_page" not in icon or (icon["printed_page"] is not None and
                (type(icon["printed_page"]) is not int or icon["printed_page"] < 1)):
            raise ValueError("Icon needs a positive printed_page or null for a leaf without an Arabic page number.")
        if 'pdf_page' in icon and icon['pdf_page'] is None:
            if (icon['printed_page'] is not None or
                    not isinstance(icon.get('source_location'), str) or
                    not icon['source_location'].strip()):
                raise ValueError("A non-PDF icon needs source_location and null printed_page.")
        elif type(icon.get('pdf_page')) is not int or icon['pdf_page'] < 1:
            raise ValueError("Icon needs a positive pdf_page or null with source_location.")
        for key in ("recommended_min_px",):
            if type(icon.get(key)) is not int or icon[key] < 1:
                raise ValueError(f"Icon needs a positive {key}.")
        index = icon.get("source_index")
        if type(index) is not int or not 0 <= index < len(m["sources"]):
            raise ValueError("Icon needs a valid source_index.")
        location = icon.get("catalogue_location")
        if location is not None:
            if not isinstance(location, dict) or not {"source_index", "printed_page", "pdf_page"} <= location.keys():
                raise ValueError("An earlier catalogue location needs its source index and page locators.")
            earlier = location["source_index"]
            if type(earlier) is not int or not 0 <= earlier < len(m["sources"]):
                raise ValueError("Invalid earlier catalogue source index.")
            for key in ("printed_page", "pdf_page"):
                page = location[key]
                if page is not None and (type(page) is not int or page < 1):
                    raise ValueError("Invalid earlier catalogue page.")
            if location["pdf_page"] is None and not (
                    isinstance(location.get("source_location"), str) and location["source_location"].strip()):
                raise ValueError("An earlier non-PDF witness needs a source location.")
        if not isinstance(icon.get("tags"), list) or any(not isinstance(t, str) for t in icon["tags"]):
            raise ValueError("Icon tags must be a list of strings.")
        entry = recipe["glyphs"].get(chr(int(cp, 16)))
        if not entry:
            raise ValueError("Every icon needs a documented historical crop.")
        layers = icon.get("multitone_layers", [])
        if layers:
            if not isinstance(layers, list) or not 2 <= len(layers) <= 3:
                raise ValueError("Multi-tone icons need two or three layers.")
            roles = []
            for layer in layers:
                if (not isinstance(layer, dict)
                        or layer.get("role") not in ("primary", "secondary", "tertiary")
                        or layer.get("glyph") != icon["glyph"] + "." + layer["role"]
                        or layer["glyph"] in glyphs
                        or type(layer.get("opacity")) not in (int, float)
                        or not 0 < layer["opacity"] <= 1):
                    raise ValueError("Invalid or duplicate multitone glyph/opacity.")
                glyphs.add(layer["glyph"])
                roles.append(layer["role"])
            if roles != ["primary", "secondary", "tertiary"][:len(layers)]:
                raise ValueError("Tone layers must be primary, secondary, then optional tertiary.")
            if not isinstance(entry.get("multitone"), dict):
                raise ValueError("Three-tone layers need a documented tonal recipe.")
        ref = path / entry["file"]
        if not ref.resolve().is_relative_to((path / "reference").resolve()) or not source_exists(ref):
            raise ValueError("Icon crop must use a local reference file.")
        box = entry.get("box", [])
        if (not isinstance(box, list) or len(box) != 4 or any(type(v) is not int for v in box)
                or not 0 <= box[0] < box[2] or not 0 <= box[1] < box[3]):
            raise ValueError("Icon crop lies outside its reference image.")
        # Sparse catalogue checks use the committed file list. Package checks
        # have the scan itself and verify the crop against its native dimensions.
        if ref.is_file():
            with Image.open(ref) as im:
                if box[2] > im.width or box[3] > im.height:
                    raise ValueError("Icon crop lies outside its reference image.")


def normalize(font, m):
    font.recalcTimestamp = False
    font["head"].created = font["head"].modified = EPOCH
    font["head"].fontRevision = float(m["version"])
    font["OS/2"].fsType = 0
    # Windows uses these values as clipping limits. Include all accented outlines.
    glyph_set = font.getGlyphSet()
    bounds = BoundsPen(glyph_set)
    for glyph in glyph_set.values():
        glyph.draw(bounds)
    if bounds.bounds:
        font["OS/2"].usWinAscent = max(font["OS/2"].usWinAscent, math.ceil(bounds.bounds[3]))
        font["OS/2"].usWinDescent = max(font["OS/2"].usWinDescent, math.ceil(-bounds.bounds[1]))
    copyright_text = COPYRIGHT_NOTICE + ". Historical design: " + m["designer"] + "."
    names = {
        0: copyright_text, 1: m["name"], 2: m["style"],
        3: f'{m["postscript_name"]};{m["version"]}',
        4: f'{m["name"]} {m["style"]}', 5: "Version " + m["version"],
        6: m["postscript_name"], 8: COPYRIGHT_HOLDER, 9: m["designer"],
        10: m["description"], 11: "https://github.com/haroldus-/font-revival",
        13: font_license_text(),
        14: FONT_LICENSE_URL,
        16: m["name"], 17: m["style"],
    }
    for name_id, value in names.items():
        font["name"].removeNames(nameID=name_id)
        font["name"].setName(value, name_id, 3, 1, 0x409)
    if "DSIG" in font:
        del font["DSIG"]
    if "CFF " in font:
        cff = font["CFF "].cff
        cff.fontNames = [m["postscript_name"]]
        top = cff.topDictIndex[0]
        top.version = m["version"]
        top.FamilyName = m["name"]
        top.FullName = names[4]
        top.Notice = copyright_text
        top.Copyright = COPYRIGHT_NOTICE


def apply_glyphs(font, folder, names=None):
    top = font["CFF "].cff.topDictIndex[0]
    for path in sorted(folder.glob("*.json")):
        if names is not None and path.stem not in names:
            continue
        data = json.loads(path.read_text())
        name = data["glyph"]
        if name != path.stem or name not in font.getGlyphOrder():
            raise ValueError(f"Invalid glyph override: {path}")
        width = data["advance_width"]
        if not isinstance(width, int) or not 0 <= width <= 65535:
            raise ValueError(f"Invalid advance width: {path}")
        pen = T2CharStringPen(width, None,
                             roundTolerance=0 if data.get('preserve_coordinates') else 0.5)
        parse_path(data["path"], pen)
        top.CharStrings[name] = pen.getCharString(private=top.Private, globalSubrs=top.GlobalSubrs,
                                                optimize=not data.get('preserve_commands', False))
        bounds = BoundsPen(None)
        parse_path(data["path"], bounds)
        font["hmtx"].metrics[name] = (width, round(bounds.bounds[0]) if bounds.bounds else 0)


def load_source(path, m, encoded_only=False):
    font = TTFont(recalcTimestamp=False, cfg=FONT_CONFIG)
    font.importXML(path / "source" / "font.ttx")
    if "CFF " not in font or "fvar" in font:
        raise ValueError("The canonical source must be a static CFF OpenType font.")
    names = set(font.getBestCmap().values()) | {'.notdef'} if encoded_only else None
    apply_glyphs(font, path / "source" / "glyphs", names=names)
    normalize(font, m)
    return font


def truetype_approximations(path, font):
    """Read explicitly reviewed format-specific drawings, bound to their master."""
    result = {}
    glyphs = font.getGlyphSet()
    for file in sorted((path / 'source/truetype-glyphs').glob('*.json')):
        item = json.loads(file.read_text())
        name = item.get('glyph')
        if name != file.stem or name not in glyphs or not item.get('notes'):
            raise ValueError(f'Invalid TrueType approximation: {file}')
        pen = SVGPathPen(glyphs); glyphs[name].draw(pen)
        signature = hashlib.sha256(pen.getCommands().encode()).hexdigest()
        if item.get('master_sha256') != signature:
            raise ValueError(f'Stale TrueType approximation: {file}')
        if item.get('advance_width') != font['hmtx'][name][0]:
            raise ValueError(f'TrueType approximation changes spacing: {file}')
        if not 0 <= item.get('max_bound_delta', -1) <= 64:
            raise ValueError(f'Invalid approximation bounds allowance: {file}')
        result[name] = item
    return result


def subdivide_engraved_rules(glyph, units):
    """Keep long sides of fine horizontal rules distinct under light auto-hinting."""
    if glyph.numberOfContours <= 0:
        return
    points, flags, ends = GlyphCoordinates(), bytearray(), []
    start = 0
    limit = max(1, round(units / 100))
    for end in glyph.endPtsOfContours:
        # Only small, separate contours qualify. Leave the enclosing engraving,
        # curves and diagonals alone, including the ends of clipped rules.
        ys = [glyph.coordinates[i][1] for i in range(start, end + 1)]
        thin = 0 < max(ys) - min(ys) <= 0.008 * units
        for i in range(start, end + 1):
            x, y = glyph.coordinates[i]
            points.append((x, y))
            flags.append(glyph.flags[i])
            j = i + 1 if i < end else start
            x2, y2 = glyph.coordinates[j]
            if thin and y == y2 and glyph.flags[i] & glyph.flags[j] & flagOnCurve:
                # Collinear on-curve points preserve the exact area and extents.
                parts = math.ceil(abs(x2 - x) / limit)
                for k in range(1, parts):
                    points.append((x + round((x2 - x) * k / parts), y))
                    flags.append(flagOnCurve)
        ends.append(len(points) - 1)
        start = end + 1
    glyph.coordinates, glyph.flags, glyph.endPtsOfContours = points, flags, ends


def engraving_program():
    # Enable monochrome dropout control at all sizes. Inhibit grid fitting so
    # native TrueType renderers preserve the original widths of the fine lines.
    program = Program()
    program.fromAssembly(["PUSHW[ ]", "511", "SCANCTRL[ ]", "PUSHB[ ]", "1 1", "INSTCTRL[ ]"])
    return program


def to_truetype(otf, preserve_origins=False, approximations=None, preserve_rules=False):
    font = copy.deepcopy(otf)
    glyph_set = font.getGlyphSet()
    glyphs = {}
    visible = set(font.getBestCmap().values()) | {'.notdef'}
    for name in font.getGlyphOrder():
        pen = TTGlyphPen(glyph_set)
        converter = Cu2QuPen(pen, max_err=0.5, reverse_direction=True)
        if name in (approximations or {}):
            parse_path(approximations[name]['path'], converter)
        else:
            glyph_set[name].draw(converter)
        glyphs[name] = pen.glyph()
        if preserve_rules:
            subdivide_engraved_rules(glyphs[name], font["head"].unitsPerEm)
    # Resolve components after every referenced glyph has been converted.
    for name, glyph in glyphs.items():
        coordinates, contours, _ = glyph.getCoordinates(glyphs)
        point_limit = MAX_TRUETYPE_POINTS if name in visible else 65535
        if len(coordinates) > point_limit:
            raise ValueError(f'{name} exceeds the font renderer point limit ({point_limit}); prepare and review a format-specific approximation.')
        if len(contours) >= 4095:
            raise ValueError(f'{name} exceeds the font renderer contour limit; prepare and review a format-specific approximation.')
    del font["CFF "]
    font.sfntVersion = "\x00\x01\x00\x00"
    builder = FontBuilder(font=font)
    builder.isTTF = True
    builder.setupGlyf(glyphs)
    builder.setupMaxp()
    if preserve_rules:
        font["prep"] = newTable("prep")
        font["prep"].program = engraving_program()
        font["maxp"].maxStackElements = 2
        font["gasp"] = newTable("gasp")
        font["gasp"].version = 1
        font["gasp"].gaspRange = {0xFFFF: 0x0A}  # Grayscale and symmetric smoothing.
    old_post = font["post"]
    builder.setupPost(keepGlyphNames=True, italicAngle=old_post.italicAngle,
                      underlinePosition=old_post.underlinePosition,
                      underlineThickness=old_post.underlineThickness,
                      isFixedPitch=old_post.isFixedPitch)
    # Quadratic control points can extend beyond the cubic curve's tight bounds.
    # Windows clipping limits must cover the bounds written to the TTF head too.
    for name, glyph in glyphs.items():
        glyph.recalcBounds(font['glyf'])
        if glyph.numberOfContours:
            if preserve_origins:
                # TrueType positions its control-point box using hmtx.lsb.
                # CFF uses a tight curve bound, which can differ substantially.
                # Keep icon layers and joining strokes at their CFF origins.
                advance = font['hmtx'][name][0]
                font['hmtx'][name] = (advance, glyph.xMin)
            font['OS/2'].usWinAscent = max(font['OS/2'].usWinAscent, glyph.yMax)
            font['OS/2'].usWinDescent = max(font['OS/2'].usWinDescent, -glyph.yMin)
    return font


class CFFPointPen(BasePen):
    """Count cubic outline points, dropping repeated closing endpoints."""
    def __init__(self):
        super().__init__(None)
        self.points = 0
        self.contour_points = 0

    def _moveTo(self, point):
        self.start = self.last = point
        self.points += 1
        self.contour_points = 1

    def _lineTo(self, point):
        self.last = point
        self.points += 1
        self.contour_points += 1

    def _curveToOne(self, a, b, point):
        self.last = point
        self.points += 3
        self.contour_points += 3

    def _closePath(self):
        if self.contour_points > 1 and self.last == self.start:
            self.points -= 1

    def _endPath(self):
        pass


def cff_point_count(svg):
    pen = CFFPointPen()
    parse_path(svg, pen)
    return pen.points


def oversized_cff_program(font):
    """Check serialized CFF1 glyphs and subroutines without modifying the master."""
    from itertools import chain
    top = font['CFF '].cff.topDictIndex[0]
    programs = chain((top.CharStrings[name] for name in font.getGlyphOrder()),
                     top.GlobalSubrs, getattr(top.Private, 'Subrs', ()))
    for program in programs:
        if program.bytecode is None:
            program = copy.copy(program)
            program.compile()
        if len(program.bytecode) > MAX_CFF_PROGRAM_BYTES:
            return True
    return False


def split_cff_charstrings(font, max_bytes):
    """Losslessly split long, unhinted CFF programs into shallow subroutines."""
    from fontTools.misc.psCharStrings import T2CharString, calcSubrBias
    if not 32 <= max_bytes <= MAX_CFF_PROGRAM_BYTES:
        raise ValueError('CFF charstring chunk size must be between 32 and 65535 bytes.')
    top = font['CFF '].cff.topDictIndex[0]
    subrs = top.GlobalSubrs
    drawings = {'rmoveto', 'hmoveto', 'vmoveto', 'rlineto', 'hlineto', 'vlineto',
                'rrcurveto', 'hhcurveto', 'vvcurveto', 'hvcurveto', 'vhcurveto',
                'rcurveline', 'rlinecurve', 'flex', 'hflex', 'hflex1', 'flex1'}
    pending, chunks = [], []
    for name in font.getGlyphOrder():
        charstring = top.CharStrings[name]
        charstring.compile()
        if len(charstring.bytecode) <= max_bytes:
            continue
        if len(subrs) or getattr(charstring.private, 'Subrs', None):
            raise ValueError('Long CFF programs must be desubroutinized before splitting.')
        data = charstring.bytecode
        index = start = previous = 0
        first = len(chunks)
        while index < len(data):
            token_start = index
            token, operator, index = charstring.getToken(index)
            if not operator:
                continue
            if token == 'endchar':
                if index != len(data) or token_start != previous:
                    raise ValueError(f'{name}: unsupported endchar operands in long CFF program.')
                if previous > start:
                    chunks.append((data[start:previous] + b'\x0b', charstring.private))
                break
            if token not in drawings:
                raise ValueError(f'{name}: unsupported operator {token} in long CFF program.')
            # Drawing operators empty the operand stack. Keep each instruction
            # intact, retain its exact bytes, and reserve one byte for return.
            if index - start + 1 > max_bytes:
                if previous == start:
                    raise ValueError(f'{name}: one CFF instruction exceeds the chunk limit.')
                chunks.append((data[start:previous] + b'\x0b', charstring.private))
                start = previous
                if index - start + 1 > max_bytes:
                    raise ValueError(f'{name}: one CFF instruction exceeds the chunk limit.')
            previous = index
        else:
            raise ValueError(f'{name}: long CFF program has no endchar.')
        pending.append((charstring, range(first, len(chunks))))
    if len(chunks) > 65535:
        raise ValueError('Too many CFF subroutines for a single font.')
    for data, private in chunks:
        subrs.append(T2CharString(bytecode=data, private=private, globalSubrs=subrs))
    bias = calcSubrBias(subrs)
    for charstring, indexes in pending:
        program = []
        for index in indexes:
            program.extend([index - bias, 'callgsubr'])
        charstring.setProgram(program + ['endchar'])
        charstring.compile()
        if len(charstring.bytecode) > 65535:
            raise ValueError('CFF subroutine dispatcher exceeds the format limit.')


def font_delivery_master(font, m, approximations=None, decompositions=None):
    """Prepare downloadable outlines while preserving the full artwork master."""
    encoded = m.get('font_export_glyphs') == 'encoded'
    if not encoded and not m.get('otf_uses_truetype_approximations') and not m.get('cff_charstring_chunk_bytes') and not decompositions:
        if not oversized_cff_program(font):
            return font
        exported = copy.deepcopy(font)
        split_cff_charstrings(exported, 60000)
        return exported
    from fontTools import subset
    exported = copy.deepcopy(font)
    # XML-loaded CFF masters acquire this list only when first compiled.
    top = exported['CFF '].cff.topDictIndex[0]
    if top.charset is None:
        top.charset = exported.getGlyphOrder()
    options = subset.Options()
    options.name_IDs = ['*']
    options.name_languages = ['*']
    options.name_legacy = True
    options.glyph_names = True
    options.notdef_outline = True
    if encoded:
        selection = subset.Subsetter(options=options)
        selection.populate(unicodes=font.getBestCmap())
        selection.subset(exported)
    if m.get('otf_uses_truetype_approximations'):
        top = exported['CFF '].cff.topDictIndex[0]
        for name, item in (approximations or {}).items():
            pen = T2CharStringPen(item['advance_width'], None, roundTolerance=0)
            parse_path(item['path'], pen)
            top.CharStrings[name] = pen.getCharString(private=top.Private, globalSubrs=top.GlobalSubrs)
            bounds = BoundsPen(None)
            parse_path(item['path'], bounds)
            exported['hmtx'][name] = (item['advance_width'], round(bounds.bounds[0]))
        for name, glyph in exported.getGlyphSet().items():
            counter = CFFPointPen()
            glyph.draw(counter)
            if counter.points > MAX_RENDERER_POINTS:
                raise ValueError(f'{name}: downloadable CFF outline exceeds the renderer point limit; review its approximation.')
    if decompositions:
        from font_parts import add_parts
        add_parts(exported, decompositions)
    if m.get('cff_charstring_chunk_bytes'):
        split_cff_charstrings(exported, m['cff_charstring_chunk_bytes'])
    elif oversized_cff_program(exported):
        split_cff_charstrings(exported, 60000)
    return exported


def fit_pdf(c, text, name, size, x, y, width, *, shape=False):
    measured = pdfmetrics.stringWidth(text, name, size)
    if shape and text:
        # Shape the entire line so lookups can see both sides of a space.
        # ReportLab enables discretionary ligatures by default in shapeFragWord.
        if not pdfmetrics.getFont(name).shapable:
            raise ValueError("Shaped PDF samples require a TrueType font and uharfbuzz.")
        style = argparse.Namespace(fontName=name, fontSize=size)
        measured, (_, text) = shapeFragWord([measured, (style, text)], features={"dlig": False})
    size = min(size, size * width / max(measured, 1))
    c.setFont(name, size)
    c.drawString(x, y, text)


def proof_profile(path):
    profile = path / "source" / "proof.json"
    return json.loads(profile.read_text()) if profile.is_file() else {}


def fit_wide_proof_glyphs(path):
    return proof_profile(path).get("fit_wide_glyphs") is True


def proof_extents(font):
    """Conservative vertical distances from the baseline, measured in ems."""
    head = font["head"]
    return max(0, head.yMax) / head.unitsPerEm, max(0, -head.yMin) / head.unitsPerEm


def register_pdf_font(name, file):
    # ReportLab caches faces by the internal PostScript name. Two revisions of
    # the same family otherwise render as the first face in a comparison proof.
    with TTFont(file, recalcTimestamp=False) as font:
        extents = proof_extents(font)
        unique_name = font["name"].getDebugName(6) + "-" + digest(Path(file))[:12]
        font["name"].removeNames(nameID=6)
        font["name"].setName(unique_name, 6, 3, 1, 0x409)
        stream = io.BytesIO()
        font.save(stream)
    stream.seek(0)
    pdfmetrics.registerFont(PDFont(name, stream))
    return extents


def specimen_pdf_text(text, profile):
    """Place a simple unpointed RTL sample in visual order for ReportLab."""
    if profile.get("specimen_direction") != "rtl":
        return text
    if any(unicodedata.bidirectional(ch) not in {"R", "WS", "CS", "ON"}
           or unicodedata.mirrored(ch) for ch in text):
        raise ValueError("RTL specimen samples require unpointed RTL text and simple punctuation.")
    return text[::-1]


def specimen(path, m):
    folder = path / "specimens"
    folder.mkdir(exist_ok=True)
    ttf = path / "fonts" / f'{m["postscript_name"]}.ttf'
    with TTFont(ttf) as font:
        codepoints = sorted(font.getBestCmap())
    def supported(text):
        return (''.join(ch for ch in text if ord(ch) in codepoints).strip()
                if "character_set" in m else text)
    title = m["name"]
    profile = proof_profile(path)
    neutral_title = profile.get("specimen_title") == "neutral"
    shape = profile.get("shape_pdf_samples") is True
    if (not neutral_title and "character_set" in m and m.get("character_style") == "capitals-only"
            and not any(ord(ch) in codepoints for ch in "abcdefghijklmnopqrstuvwxyz")):
        title = title.upper()
    pdfname = m["id"]
    register_pdf_font(pdfname, ttf)
    c = canvas.Canvas(str(folder / "specimen.pdf"), pagesize=(842, 595), invariant=1, pageCompression=1)
    c.setTitle(m["name"] + " | Font Revival specimen")
    c.setAuthor(COPYRIGHT_HOLDER)
    c.setFillColor(HexColor(PAPER)); c.rect(0, 0, 842, 595, fill=1, stroke=0)
    c.setFillColor(HexColor(ACCENT)); c.setFont("Helvetica", 10)
    c.drawString(42, 550, f'FONT REVIVAL     /     {m["year"]}     /     {m["version"]}')
    c.setFillColor(HexColor(INK))
    if neutral_title:
        fit_pdf(c, title, "Helvetica", 54, 42, 431, 758)
    else:
        fit_pdf(c, supported(title), pdfname, 82, 42, 431, 758, shape=shape)
    fit_pdf(c, specimen_pdf_text(m["sample_text"], profile), pdfname, 43, 42, 339, 758, shape=shape)
    rows = profile.get("specimen_rows")
    if rows is None:
        figures = "0123456789  & ! ? @ $ % ( )"
        if "character_set" in m:
            figures = "0123456789 " + ''.join(chr(cp) for cp in codepoints
                                           if not chr(cp).isalnum() and not chr(cp).isspace())
        rows = ("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz", figures)
    for line, y in zip(rows, (253, 200, 147)):
        fit_pdf(c, specimen_pdf_text(supported(line), profile), pdfname, 34, 42, y, 758)
    c.setStrokeColor(HexColor(ACCENT)); c.line(42, 96, 800, 96)
    c.setFont("Helvetica", 10)
    c.drawString(42, 68, "Regular  /  MIT or SIL OFL 1.1  /  Desktop + web")
    c.drawRightString(800, 68, "Preserve the character. Keep the types.")
    c.showPage()
    fit_wide = fit_wide_proof_glyphs(path)
    # Every encoded character is printed, so additions and regressions are visible.
    for start in range(0, len(codepoints), 120):
        c.setFillColor(HexColor(PAPER)); c.rect(0, 0, 842, 595, fill=1, stroke=0)
        c.setFillColor(HexColor(INK)); c.setFont("Helvetica", 11)
        c.drawString(42, 558, f'{m["name"]} / Character inventory / {len(codepoints)} encoded characters')
        for i, cp in enumerate(codepoints[start:start + 120]):
            x, y = 42 + (i % 15) * 51, 488 - (i // 15) * 60
            if fit_wide:
                fit_pdf(c, chr(cp), pdfname, 27, x, y, 45)
            else:
                c.setFont(pdfname, 27); c.drawString(x, y, chr(cp))
            c.setFont("Helvetica", 6); c.drawString(x, y - 15, f"U+{cp:04X}")
        c.showPage()
    c.save()
    image = Image.new("RGB", (1600, 820), PAPER)
    draw = ImageDraw.Draw(image)
    label = ImageFont.load_default(size=21)
    draw.text((70, 42), f'FONT REVIVAL   /   {m["year"]}   /   MIT or SIL OFL 1.1', font=label, fill=ACCENT)
    preview_rows = profile.get("specimen_rows", ("ABCDEFGHIJKLMNOPQRSTUVWXYZ",
                                                "abcdefghijklmnopqrstuvwxyz 0123456789"))
    preview_samples = [(title, 260, 155), (m["sample_text"], 422, 92)]
    preview_samples.extend((line, y, 64) for line, y in zip(preview_rows, (561, 681)))
    for text, y, size in preview_samples:
        if y == 260 and neutral_title:
            size = 91
            font = ImageFont.load_default(size=size)
        else:
            text = supported(text)
            font = ImageFont.truetype(str(ttf), size)
        width = draw.textlength(text, font=font)
        if width > 1460:
            size = max(1, int(size * 1460 / width))
            font = (ImageFont.load_default(size=size) if y == 260 and neutral_title
                    else ImageFont.truetype(str(ttf), size))
        draw.text((70, y), text, font=font, fill=INK, anchor="ls")
    draw.line((70, 754, 1530, 754), fill=ACCENT, width=2)
    draw.text((70, 779), "PRESERVE THE CHARACTER. KEEP THE TYPES.", font=label, fill=ACCENT)
    image.save(folder / "preview.png", optimize=False)


def source_review(path, m):
    """Pair documented crops with released glyphs, then show words at four sizes."""
    manifest = path / "source" / "tracing.json"
    if not manifest.exists():
        return
    recipe = json.loads(manifest.read_text())
    entries = recipe["glyphs"]
    # A later pen drawing can use a different impression while the original
    # tracing recipe remains reproducible.
    review_crops = recipe.get("review_crops", {})
    for ch, crop in review_crops.items():
        if crop["file"] not in {source["file"] for source in m["sources"]}:
            raise ValueError(f"Undocumented review crop for {ch!r}")
    companions = path / "source" / "companions.json"
    drawings = ({} if recipe.get("mode") == "glyph-revision" and not companions.exists()
                else json.loads(companions.read_text())["glyphs"])
    capitals_only = m.get("character_style") == "capitals-only"
    chars = recipe.get("review_characters", "ABCDEFGHIJKLMNOPQRSTUVWXYZ" +
                       ("" if capitals_only else "abcdefghijklmnopqrstuvwxyz") + "0123456789&$")
    fontname = m["id"] + "-source-review"
    above, below = register_pdf_font(fontname, path / "fonts" / f'{m["postscript_name"]}.ttf')
    profile = proof_profile(path)
    glyph_size = 53
    if profile.get("deep_descenders") is True:
        # The scan ends 60 points above the baseline. The next 9 pt
        # caption starts 42 points below it. Leave four points of air.
        glyph_size *= min(1, 56 / max(1, 53 * above), 29 / max(1, 53 * below))
    c = canvas.Canvas(str(path / "specimens" / "source-review.pdf"), pagesize=(842, 595), invariant=1)
    c.setTitle(m["name"] + " | Historical source review")
    c.setAuthor(COPYRIGHT_HOLDER)
    images = {}
    fit_wide = fit_wide_proof_glyphs(path)
    for start in range(0, len(chars), 24):
        c.setFont("Helvetica", 14)
        c.drawString(36, 565, m["name"] + " / Source above, revival below")
        c.setFont("Helvetica", 8)
        c.drawString(36, 549, "Native specimen crops and revived outlines. Source selection and preparation: source/tracing.json.")
        for i, ch in enumerate(chars[start:start+24]):
            x, y = 36 + (i % 8)*97, 516 - (i // 8)*164
            c.setFont("Helvetica", 9)
            # The label font uses WinAnsi; fractions and other Unicode forms
            # outside that encoding need a readable codepoint label.
            try:
                ch.encode("cp1252")
                label = ch
            except UnicodeEncodeError:
                label = f"U+{ord(ch):04X}"
            redrawn = ch in drawings or ch in review_crops
            c.drawString(x, y, label + (" / redrawn" if redrawn else " / traced"))
            entry = review_crops.get(ch, entries.get(ch))
            if entry:
                file = path / entry["file"]
                if file not in images:
                    images[file] = Image.open(file).convert("RGB")
                crop = images[file].crop(entry["box"])
                if entry.get("rotation"):
                    crop = crop.rotate(entry["rotation"], expand=True)
                factor = min(80/crop.width, 52/crop.height)
                c.drawImage(ImageReader(crop), x, y-62, crop.width*factor, crop.height*factor)
            else:
                c.setFont("Helvetica", 8)
                c.drawString(x, y-35, "Inferred companion")
            if fit_wide:
                fit_pdf(c, ch, fontname, glyph_size, x, y-122, 90)
            else:
                c.setFont(fontname, glyph_size)
                c.drawString(x, y-122, ch)
        c.showPage()
    c.setFont("Helvetica", 14)
    c.drawString(36, 555, m["name"] + " / Words and spacing")
    lines = recipe.get("review_words", [m["sample_text"], "AVATAR WAVY TYPE", "BANK QUARTZ 0123456789",
                                       "Mixed case maps to capitals." if capitals_only else "Quick jigs, waltzes & rhythms."])
    baselines = (430, 310, 200, 95) if profile.get("deep_descenders") is True else (430, 320, 225, 145)
    for size, y, line in zip((64, 36, 24, 16), baselines, lines):
        c.setFont("Helvetica", 9)
        c.drawString(36, y+65, f"{size} pt maximum")
        fit_pdf(c, specimen_pdf_text(line, profile), fontname, size, 36, y, 770,
                shape=profile.get("shape_pdf_samples") is True)
    c.save()


def family_readme(m, stats):
    ps = m["postscript_name"]
    sources = "\n".join(
        f'{i}. [{s["title"]}]({s["url"]}) — {s["rights"]} '
        f'[Rights basis]({s["rights_url"]}).' for i, s in enumerate(m["sources"], 1)
    )
    return f'''# {m["name"]}

{m["description"]}

![{m["name"]} specimen](specimens/preview.png)

**{m["year"]} · {m["style"]} · Version {m["version"]} · {stats["characters"]} characters{ ' · Capitals only' if m.get('character_style') == 'capitals-only' else ''} · MIT or SIL OFL 1.1**

[OTF](fonts/{ps}.otf) · [TTF](fonts/{ps}.ttf) · [WOFF2](web/{ps}.woff2) · [PDF specimen](specimens/specimen.pdf) · [Changes](CHANGELOG.md)

## Use

Install either desktop format. For websites, copy `web/`, include `font.css`,
and use `font-family: "{m["name"]}"`. Designed for display sizes.

## Design

**Designer:** {m["designer"]}

**Foundry:** {m["foundry"]}

**Observed:** {m["observed"]}

**Reconstructed:** {m["reconstructed"]}

## Sources

{sources}

Source images are in `reference/`; the source record is [font.json](font.json).
Historical reference material retains the rights status recorded there.
{m["copyright"]}. {font_license_readme()}

## Build or improve

From the repository root:

```sh
python scripts/fontrevival.py build {m["id"]}
python scripts/fontrevival.py check {m["id"]}
```

Edit `source/font.ttx` or export an individual glyph with
`python scripts/fontrevival.py glyph {m["id"]} j`.
Follow the shared [revival workflow](../../docs/WORKFLOW.md) for additions and revisions.
'''


def family_files(path):
    """Release inputs and outputs, excluding ignored Python runtime caches."""
    return sorted(p for p in path.rglob('*') if p.is_file()
                  and '__pycache__' not in p.relative_to(path).parts
                  and p.suffix not in ('.pyc', '.pyo'))


def checksums(path):
    files = [p for p in family_files(path) if p.name != "SHA256SUMS.txt"]
    return "".join(f"{digest(p)}  {p.relative_to(path).as_posix()}\n" for p in files)


def icon_records(m, font):
    """SVGs and CSS share the master, cmap, advances and em box with the fonts."""
    records = []
    glyphs = font.getGlyphSet()
    for icon in m["icons"]:
        if font.getBestCmap().get(int(icon["codepoint"], 16)) != icon["glyph"]:
            raise ValueError(f'{icon["id"]}: icon mapping differs from the master.')
        pen = SVGPathPen(glyphs)
        glyphs[icon["glyph"]].draw(pen)
        advance = font["hmtx"][icon["glyph"]][0]
        height = font["hhea"].ascent - font["hhea"].descent
        tones = []
        for layer in icon.get("multitone_layers", []):
            if layer["glyph"] not in glyphs:
                raise ValueError(f'Missing multitone layer {layer["glyph"]}.')
            tone = SVGPathPen(glyphs); glyphs[layer["glyph"]].draw(tone)
            tones.append(layer | {"path": tone.getCommands()})
        records.append(icon | {"path": pen.getCommands(), "tones": tones, "advance_width": advance,
                               "viewBox": f'0 {-font["hhea"].ascent} {advance} {height}',
                               "aspect_ratio": advance / height})
    if m.get('compact_svg_paths'):
        from svg_paths import compact
        for record in records:
            record['path'] = compact(record['path'])
            for tone in record['tones']:
                tone['path'] = compact(tone['path'])
    assign_icon_sprites(m, records)
    return records


def gallery_icon_records(path, m, font):
    """Display the paths from the downloadable SVGs in their registered font frames."""
    records = []
    mapping = font.getBestCmap()
    for icon in m['icons']:
        if mapping.get(int(icon['codepoint'], 16)) != icon['glyph']:
            raise ValueError(f'{icon["id"]}: icon mapping differs from its font.')
        root = ET.parse(path / 'svg' / (icon['id'] + '.svg')).getroot()
        drawing = root.find('{http://www.w3.org/2000/svg}path').attrib['d']
        advance = font['hmtx'][icon['glyph']][0]
        height = font['hhea'].ascent - font['hhea'].descent
        tones = []
        if icon.get('multitone_layers'):
            layered = ET.parse(path / 'svg/multitone' / (icon['id'] + '.svg')).getroot()
            paths = layered.findall('{http://www.w3.org/2000/svg}path')
            if len(paths) != len(icon['multitone_layers']):
                raise ValueError(f'{icon["id"]}: generated tone count differs from its manifest.')
            tones = [layer | {'path': element.attrib['d']} for layer, element in zip(icon['multitone_layers'], paths)]
        expected_box = f'0 {-font["hhea"].ascent} {advance} {height}'
        if root.attrib['viewBox'] != expected_box:
            raise ValueError(f'{icon["id"]}: generated SVG frame differs from its font.')
        records.append(icon | {'path': drawing, 'tones': tones, 'advance_width': advance,
                               'viewBox': expected_box, 'aspect_ratio': advance / height})
    assign_icon_sprites(m, records)
    return records


def source_icon_records(path, m, font):
    """Apply private artwork edits one icon at a time for large collections.

    The encoded-only release font has already received every encoded edit.
    Streaming the private layers avoids holding millions of unused CFF operands
    in memory while compiling the monochrome desktop and web fonts.
    """
    if m.get('font_export_glyphs') != 'encoded':
        return icon_records(m, font)
    top = font['CFF '].cff.topDictIndex[0]
    records = []
    for icon in m['icons']:
        names = {layer['glyph'] for layer in icon.get('multitone_layers', [])}
        originals = {name: top.CharStrings[name] for name in names}
        metrics = {name: font['hmtx'][name] for name in names}
        try:
            apply_glyphs(font, path / 'source/glyphs', names=names)
            records.extend(icon_records(m | {'icons': [icon]}, font))
        finally:
            for name, drawing in originals.items():
                top.CharStrings[name] = drawing
                font['hmtx'][name] = metrics[name]
    assign_icon_sprites(m, records)
    return records


def assign_icon_sprites(m, records):
    """Bound individual sprite files without changing icon IDs or artwork."""
    limit = m.get('sprite_max_bytes')
    if not limit:
        return
    for key, stem, artwork in (('_sprite_file', 'icons', icon_artwork),
                               ('_tone_sprite_file', 'icons-multitone', multitone_artwork)):
        part, used = 1, 100
        for record in records:
            if key == '_tone_sprite_file' and not record['tones']:
                continue
            size = len(artwork(record).encode()) + len(record['id']) + len(record['viewBox']) + 60
            if used > 100 and used + size > limit:
                part += 1
                used = 100
            record[key] = stem + (f'-{part}' if part > 1 else '') + '.svg'
            used += size


def icon_artwork(record):
    return f'<path fill="currentColor" transform="scale(1,-1)" d="{record["path"]}"/>'


def multitone_artwork(record):
    return '\n'.join(f'<path class="fr-{layer["role"]}" fill="var(--fr-{layer["role"]}-color,currentColor)" fill-opacity="var(--fr-{layer["role"]}-opacity,{layer["opacity"]:g})" transform="scale(1,-1)" d="{layer["path"]}"/>'
                     for layer in record["tones"])


def public_icon(record):
    return {k: v for k, v in record.items() if k not in ("path", "tones") and not k.startswith('_')}


def multitone_face(path, records, size=1024):
    """Prepare one in-memory font for all tonal PNGs in a collection.

    Temporary supplementary PUA mappings expose unencoded layer glyphs to the
    rasterizer. They are never saved in a release font or assigned to an icon.
    """
    from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
    with TTFont(path, recalcTimestamp=False) as font:
        table = CmapSubtable.newSubtable(12)
        table.platformID, table.platEncID, table.language = 3, 10, 0
        layers = [layer for record in records for layer in record["tones"]]
        table.cmap = {0xF0000 + i: layer["glyph"] for i, layer in enumerate(layers)}
        font["cmap"].tables = [table]
        upm, ascent = font["head"].unitsPerEm, font["hhea"].ascent
        stream = io.BytesIO(); font.save(stream)
    stream.seek(0)
    face = ImageFont.truetype(stream, size)
    return face, {name: chr(cp) for cp, name in table.cmap.items()}, upm, ascent


def render_multitone(path, record, size=1024, prepared=None):
    """Rasterise committed regions through Pillow, keeping PNG alpha."""
    face, characters, upm, ascent = prepared or multitone_face(path, [record], size)
    image = Image.new("RGBA", (math.ceil(record["advance_width"] * size / upm), size))
    for i, layer in enumerate(record["tones"]):
        mask = Image.new("L", image.size)
        ImageDraw.Draw(mask).text((0, ascent * size / upm), characters[layer["glyph"]], font=face, fill=255, anchor="ls")
        mask = mask.point(lambda alpha: round(alpha * layer["opacity"]))
        ink = Image.new("RGBA", image.size); ink.putalpha(mask)
        image = Image.alpha_composite(image, ink)
    return image


def render_dense_multitone(record, upm, ascent, size=1024):
    """Render full master vectors when their point counts exceed font limits."""
    from outline_raster import rasterize
    width = math.ceil(record['advance_width'] * size / upm)
    image = Image.new('RGBA', (width, size))
    for layer in record['tones']:
        mask = rasterize(layer['path'], width, size, size / upm, (0, ascent * size / upm))
        mask = mask.point(lambda alpha: round(alpha * layer['opacity']))
        ink = Image.new('RGBA', image.size); ink.putalpha(mask)
        image = Image.alpha_composite(image, ink)
    return image


def proof_image(image, settings, default_pixels):
    """Prepare a PDF preview without changing the standalone artwork."""
    preview = image.copy()
    maximum = settings.get('max_pixels', default_pixels)
    preview.thumbnail((maximum, maximum), Image.Resampling.LANCZOS)
    if settings.get('jpeg_quality'):
        if preview.mode == 'RGBA':
            paper = Image.new('RGBA', preview.size, 'white')
            paper.alpha_composite(preview)
            preview = paper
        encoded = io.BytesIO()
        preview.convert('L').save(encoded, format='JPEG', quality=settings['jpeg_quality'])
        encoded.seek(0)
        return ImageReader(encoded)
    return ImageReader(preview)


def specimen_label(value):
    """Only prefix bare item numbers. Plates also carry headings and unnumbered cuts."""
    return 'No. ' + value if value[0].isdigit() else value


def icon_folio(m, icon):
    """Read nonnumeric folios from the impression used for the drawing."""
    if icon["printed_page"] is not None:
        return icon["printed_page"]
    folio = m["sources"][icon["source_index"]].get("printed_folio")
    if folio is not None and (not isinstance(folio, str) or not re.fullmatch(r"[A-Za-z0-9]+|[0-9]+\*", folio)):
        raise ValueError("A printed_folio must be alphanumeric or a number followed by an asterisk.")
    return folio


def icon_proof_crop(source, entry):
    crop = source.crop(entry["box"])
    rotation = entry.get("proof_rotation", entry.get("rotation", 0))
    if "proof_rotation" in entry and (type(rotation) is not int or rotation not in (0, 90, 180, 270)):
        raise ValueError("The proof_rotation must be 0, 90, 180 or 270 degrees.")
    return crop.rotate(rotation, expand=True) if rotation else crop


def draw_proof_caption(draw, y, width, font, fill, text, detail=None):
    """Reserve both margins and keep a long reference on its own line."""
    line = text if detail is None else f'{text} / {detail}'
    for size in range(font.size, 13, -1):
        face = font if size == font.size else ImageFont.load_default(size=size)
        lines = (text, detail) if detail is not None and size <= 18 else (line,)
        if all(face.getbbox(part)[2] <= width - 80 for part in lines):
            for row, part in enumerate(lines):
                draw.text((40, y + 24 * row), part, font=face, fill=fill)
            return
    raise ValueError(f'Icon proof caption is too long: {line}')


def draw_proof_title(c, title, icon):
    c.setFont("Helvetica", 18)
    if icon['printed_page'] is None or pdfmetrics.stringWidth(title, 'Helvetica', 18) > 770:
        fit_pdf(c, title, "Helvetica", 18, 36, 553, 770)
    else:
        c.drawString(36, 553, title)


def icon_proof_steps(m, width_per_point):
    """Fit both size proofs to the same 770-point measure at actual size."""
    sizes = list(m.get('proof_sizes', (16, 24, 32, 48, 64, 96, 192)))
    gap = m.get('proof_size_gap', 22)
    while True:
        available = 770 - sum(sizes) * width_per_point
        spacing = math.floor(available / (len(sizes) - 1))
        if spacing >= min(8, gap):
            return sizes, min(gap, spacing)
        if 'proof_sizes' in m or len(sizes) == 2:
            raise ValueError("Icon proof row too wide. Choose fewer or smaller proof_sizes.")
        # Preserve the smallest and largest examples, including their true scale.
        sizes.pop(-2)


def icon_proofs(path, m, font):
    recipe = json.loads((path / "source/tracing.json").read_text())
    file = path / "fonts" / f'{m["postscript_name"]}.ttf'
    name = m["id"] + "-icons"
    vector_font = TTFont(file) if m.get('font_export_glyphs') == 'encoded' else None
    if vector_font is None:
        register_pdf_font(name, file)
    else:
        from fontTools.pens.reportLabPen import ReportLabPen
        class CanvasOutlinePen(ReportLabPen):
            def _closePath(self):
                self.path.close()
        proof_glyphs = vector_font.getGlyphSet()
        from font_parts import substitution_parts
        decomposed = substitution_parts(vector_font)
    c = canvas.Canvas(str(path / "specimens/specimen.pdf"), pagesize=(842, 595), invariant=1)
    c.setTitle(m["name"] + " | Historical icon comparison and size proof")
    c.setAuthor(COPYRIGHT_HOLDER)
    source_pages = {}
    glyphs = font.getGlyphSet()
    for i, icon in enumerate(m["icons"]):
        ch = chr(int(icon["codepoint"], 16))
        if vector_font is not None:
            # Some PDF viewers reject dense embedded TrueType glyphs.
            # One reusable vector form retains the exact TTF curves.
            form = f'icon-outline-{i}'
            c.beginForm(form, 0, font['hhea'].descent,
                        font['hmtx'][icon['glyph']][0], font['hhea'].ascent)
            outline = c.beginPath()
            for name in decomposed.get(icon['glyph'], [icon['glyph']]):
                proof_glyphs[name].draw(CanvasOutlinePen(proof_glyphs, outline))
            c.drawPath(outline, fill=1, stroke=0, fillMode=1)
            c.endForm()

        def draw_icon(x, y, size):
            if vector_font is None:
                c.setFont(name, size)
                c.drawString(x, y, ch)
            else:
                c.saveState()
                c.translate(x, y)
                c.scale(size / font['head'].unitsPerEm, size / font['head'].unitsPerEm)
                c.doForm(form)
                c.restoreState()
        entry = recipe["glyphs"][ch]
        if entry["file"] not in source_pages:
            # Full-resolution leaves are large; only the current page is needed.
            source_pages.clear()
            with Image.open(path / entry["file"]) as source:
                source_pages[entry["file"]] = source.convert("RGB")
        crop = icon_proof_crop(source_pages[entry["file"]], entry)
        gray_file = path / "png/multitone" / f'{icon["id"]}.png'
        full_gray = Image.open(gray_file).convert("RGBA") if icon.get("multitone_layers") else None
        gray = full_gray
        if gray is not None:
            gray = gray.crop(gray.getbbox())
        number = icon['specimen_number']
        identifier = specimen_label(number) if m.get('proof_specimen_labels') else 'No. ' + number
        title = f'{icon["name"]} / {identifier}'
        draw_proof_title(c, title, icon)
        folio = icon_folio(m, icon)
        page_label = f'printed p. {folio}' if folio is not None else 'unnumbered leaf'
        location = (icon['source_location'] if icon['pdf_page'] is None
                    else f'{page_label} · PDF page {icon["pdf_page"]}')
        fit_pdf(c, f'{m["name"]} · {location}', 'Helvetica', 10, 36, 529, 770)
        if icon.get('source_label'):
            fit_pdf(c, icon['source_label'], 'Helvetica', 10, 36, 508, 770)
        c.drawString(36, 481, "Historical scan")
        mono_x = 566 if gray is not None else 442
        panel_width = 230 if gray is not None else 340
        if gray is not None:
            c.drawString(301, 481, "Three-tone vector (rendered)")
            factor = min(panel_width / gray.width, 300 / gray.height)
            gray_reader = proof_image(gray, m.get('proof_tone_image', {}), 448)
            c.drawImage(gray_reader, 301, 145, gray.width*factor, gray.height*factor, mask="auto")
        c.drawString(mono_x, 481, "Monochrome vector")
        factor = min(panel_width / crop.width, 300 / crop.height)
        source_reader = proof_image(crop, m.get('proof_source_image', {}), 800)
        c.drawImage(source_reader, 36, 145, crop.width * factor, crop.height * factor)
        bounds = BoundsPen(glyphs); glyphs[icon["glyph"]].draw(bounds)
        x0, y0, x1, y1 = bounds.bounds
        scale = min(panel_width / (x1-x0), 300 / (y1-y0))
        draw_icon(mono_x - x0 * scale, 145 - y0 * scale, font["head"].unitsPerEm * scale)
        c.setFont("Helvetica", 10)
        c.drawString(36, 102, ("Observed monochrome impression; no inferred letterform. Proportions are retained."
                              if gray is None else
                              "Three distinct ink tones interpret the engraving; the solid version remains available. Proportions are retained."))
        c.drawString(36, 83, "Paper, specimen number and price are excluded. See source/METHOD.md for measured cleanup settings.")
        c.showPage()
        width_per_point = (font['hmtx'][icon['glyph']][0] / font['head'].unitsPerEm
                           if vector_font is not None else pdfmetrics.stringWidth(ch, name, 1))
        if gray is not None:
            width_per_point = max(width_per_point, full_gray.width / full_gray.height)
        proof_sizes, proof_gap = icon_proof_steps(m, width_per_point)
        if gray is not None:
            size_title = icon["name"] + " / Three-tone at different sizes"
            draw_proof_title(c, size_title, icon)
            x = 36
            tonal_reader = proof_image(full_gray, m.get('proof_tone_image', {}), 448)
            for size in proof_sizes:
                width = size * full_gray.width / full_gray.height
                c.drawImage(tonal_reader, x, 305, width, size, mask="auto")
                c.setFont("Helvetica", 9); c.drawString(x, 282, f"{size} pt")
                x += width + proof_gap
            c.setFont("Helvetica", 11)
            c.drawString(36, 180, "Sizes use the font em box. Original proportions. Raster shown in this PDF; download SVG for vector artwork.")
            c.drawString(36, 158, "The standard icon font and solid SVG remain monochrome. No additional shading has been invented.")
            c.showPage()
        size_title = icon["name"] + " / Size and inline proof"
        draw_proof_title(c, size_title, icon)
        x = 36
        for size in proof_sizes:
            c.setFont("Helvetica", 9); c.drawString(x, 282, f"{size} pt")
            draw_icon(x, 305, size)
            x += (font['hmtx'][icon['glyph']][0] * size / font['head'].unitsPerEm
                  if vector_font is not None else pdfmetrics.stringWidth(ch, name, size)) + proof_gap
        c.setFont("Helvetica", 18); c.drawString(36, 215, "Illustrated detail")
        draw_icon(220, 210, 48)
        c.setFont("Helvetica", 12)
        c.drawString(36, 147, f'Detailed cut: recommended from {icon["recommended_min_px"]} px; inspect the intended output size.')
        simplified = (path / 'source/truetype-glyphs' / f'{icon["glyph"]}.json').exists()
        if vector_font is not None and icon['glyph'] in decomposed:
            detail_note = 'Default OpenType shaping assembles the full engraving; unshaped software uses a simplified fallback.'
        else:
            detail_note = ("The font uses a reviewed compact outline; SVG retains the full tracing." if simplified else
                           "At small sizes the engraving becomes dense. No simplified substitute is supplied.")
        c.drawString(36, 126, detail_note)
        c.drawString(36, 83, f'{icon["id"]}  /  U+{icon["codepoint"]}  /  SVG, sprite and icon font use the same master.')
        c.showPage()
        # One PNG comparison per icon, and the first as the collection preview.
        im = Image.new("RGB", (1700 if gray is not None else 1200, 690), PAPER)
        draw = ImageDraw.Draw(im); label = ImageFont.load_default(size=22)
        if icon.get('source_label'):
            draw_proof_caption(draw, 24, im.width, label, INK, f'{icon["name"]} / U+{icon["codepoint"]}')
            source_label = ImageFont.load_default(size=14)
            draw_proof_caption(draw, 52, im.width, source_label, INK, icon['source_label'])
        else:
            draw_proof_caption(draw, 24, im.width, label, INK, icon['name'], f'{identifier} / {m["year"]}')
        draw.text((40, 76), "Historical scan", font=label, fill=ACCENT)
        mono_x = 1160 if gray is not None else 650
        draw.text((mono_x, 76), "Monochrome vector", font=label, fill=ACCENT)
        if gray is not None:
            draw.text((600, 76), "Three-tone vector", font=label, fill=ACCENT)
            factor = min(470/gray.width, 440/gray.height)
            tonal = gray.resize((round(gray.width*factor), round(gray.height*factor)), Image.Resampling.LANCZOS)
            im.paste(tonal, (600, 126), tonal)
        factor = min(470 / crop.width, 440 / crop.height)
        im.paste(crop.resize((round(crop.width*factor), round(crop.height*factor)), Image.Resampling.LANCZOS), (40, 126))
        pixel_scale = min(470/(x1-x0), 440/(y1-y0))
        face = ImageFont.truetype(str(file), round(font["head"].unitsPerEm*pixel_scale))
        draw.text((mono_x-x0*pixel_scale, 126+y1*pixel_scale), ch, font=face, fill=INK, anchor="ls")
        page_label = (icon['source_location'] if icon['pdf_page'] is None else
                      f'Printed p. {folio}' if folio is not None
                      else f'PDF page {icon["pdf_page"]} (unnumbered)')
        draw_proof_caption(draw, 624, im.width, label, ACCENT, page_label, 'source detail retained / MIT digital revival')
        im.save(path / "specimens" / f'{icon["id"]}.png')
        if i == 0:
            im.save(path / "specimens/preview.png")
    c.save()
    if vector_font is not None:
        vector_font.close()
    shutil.copyfile(path / "specimens/specimen.pdf", path / "specimens/source-review.pdf")


def icon_html_examples(record, base):
    """Copyable examples shared by the gallery and generated family instructions."""
    name = html.escape(record["name"], quote=True)
    icon_id = record["id"]
    variant = "multitone/" if record["tones"] else ""
    sprite = (record.get('_tone_sprite_file', 'icons-multitone.svg') if record['tones']
              else record.get('_sprite_file', 'icons.svg'))
    ink = ("""--fr-primary-color: #24251f;
    --fr-secondary-color: #a5422c;
    --fr-tertiary-color: #a5422c;
    --fr-primary-opacity: 1;
    --fr-secondary-opacity: 0.55;
    --fr-tertiary-opacity: 0.25;""" if record['tones'] else 'color: #a5422c;')
    return {
        "image": f'<img src="{base}/svg/{variant}{icon_id}.svg"\n     alt="{name}" height="96">',
        "font": f'<link rel="stylesheet" href="{base}/web/icons.css">\n<span class="fr-icon fr-{icon_id}" aria-hidden="true"\n      style="font-size:96px;color:#a5422c"></span>\n<span>{name}</span>',
        "sprite": f'''<style>
  .revival-cut {{
    display: inline-block;
    font-size: 96px;
    height: 1em;
    width: {record["aspect_ratio"]:.6f}em;
    vertical-align: middle;
    {ink}
  }}
</style>
<svg class="revival-cut" role="img" aria-label="{name}">
  <use href="{base}/web/{sprite}#{icon_id}"></use>
</svg>''',
    }


def write_icon_artwork(path, m, font, records):
    # Oversized engravings retain full master detail in SVG and tonal PNGs.
    dense_outlines = (m.get('font_export_glyphs') == 'encoded'
                      or (path / 'source/truetype-glyphs').exists())
    tonal_face = multitone_face(path / "fonts" / f'{m["postscript_name"]}.ttf', records) if any(r["tones"] for r in records) and not dense_outlines else None
    folder = path / "svg"
    folder.mkdir(exist_ok=True)
    # Avoid shipping deleted/renamed icons left over from an earlier build.
    names = {r["id"] + ".svg" for r in records}
    for old in folder.glob("*.svg"):
        if old.name not in names:
            raise ValueError(f"Obsolete generated SVG {old}; review the icon inventory before removing it.")
    symbols, gray_symbols = {}, {}
    for r in records:
        title = html.escape(r["name"])
        (folder / f'{r["id"]}.svg').write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{r["viewBox"]}" role="img" aria-label="{html.escape(r["name"], quote=True)}">\n'
            f'<title>{title}</title>\n<metadata>{m["copyright"]}; MIT. Historical source: {html.escape(m["sources"][r["source_index"]]["url"])}</metadata>\n'
            + icon_artwork(r) + '\n</svg>\n')
        symbols.setdefault(r.get('_sprite_file', 'icons.svg'), []).append(f'<symbol id="{r["id"]}" viewBox="{r["viewBox"]}">{icon_artwork(r)}</symbol>')
        if r["tones"]:
            gray_folder = path / "svg/multitone"
            gray_folder.mkdir(exist_ok=True)
            (gray_folder / f'{r["id"]}.svg').write_text(
                f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{r["viewBox"]}" role="img" aria-label="{html.escape(r["name"], quote=True)} — three-tone">\n'
                f'<title>{title} — three-tone</title>\n<metadata>{m["copyright"]}; MIT. Layered vector interpretation of source tones; paper is transparent.</metadata>\n'
                + multitone_artwork(r) + '\n</svg>\n')
            gray_symbols.setdefault(r.get('_tone_sprite_file', 'icons-multitone.svg'), []).append(f'<symbol id="{r["id"]}" viewBox="{r["viewBox"]}">{multitone_artwork(r)}</symbol>')
            png_folder = path / "png/multitone"
            png_folder.mkdir(parents=True, exist_ok=True)
            rendered = (render_dense_multitone(r, font['head'].unitsPerEm, font['hhea'].ascent)
                        if dense_outlines else render_multitone(path / "fonts" / f'{m["postscript_name"]}.ttf', r, prepared=tonal_face))
            # The raster is black ink with 256 possible alpha values. An indexed
            # alpha palette stores exactly those pixels without RGBA duplication.
            indexed = Image.frombytes("P", rendered.size, rendered.getchannel("A").tobytes())
            indexed.putpalette([0] * 768)
            indexed.save(png_folder / f'{r["id"]}.png', transparency=bytes(range(256)))
    for filename, artwork in (symbols | gray_symbols).items():
        (path / 'web' / filename).write_text('<svg xmlns="http://www.w3.org/2000/svg">\n' + '\n'.join(artwork) + '\n</svg>\n')


def build_icons(path, m, font, reuse_artwork=False):
    records = (gallery_icon_records(path, m, font) if reuse_artwork
               else source_icon_records(path, m, font))
    if not reuse_artwork:
        write_icon_artwork(path, m, font, records)
    css = ['/* ' + m["copyright"] + '; MIT. Keep LICENSE with redistributed assets. */',
           '@import url("./font.css");',
           '.fr-icon { display: inline-block; font-style: normal; font-weight: 400; font-variant: normal; text-transform: none; line-height: 1; letter-spacing: 0; }',
           '.fr-icon::before { display: inline-block; font-style: normal; font-weight: 400; font-synthesis: none; }']
    for r in records:
        css.append(f'.fr-{r["id"]} {{ font-family: "{m["name"]}"; }}')
        css.append(f'.fr-{r["id"]}::before {{ content: "\\{r["codepoint"]}"; }}')
    (path / "web/icons.css").write_text('\n'.join(css) + '\n')
    public = [public_icon(r) | {"svg": f'svg/{r["id"]}.svg',
              "sprite": f'web/{r.get("_sprite_file", "icons.svg")}#{r["id"]}', "css_class": f'fr-icon fr-{r["id"]}'} for r in records]
    for r, item in zip(records, public):
        if r["tones"]:
            item["multitone"] = {"svg": f'svg/multitone/{r["id"]}.svg', "png": f'png/multitone/{r["id"]}.png',
                                 "sprite": f'web/{r.get("_tone_sprite_file", "icons-multitone.svg")}#{r["id"]}'}
    write_json(path / "icons.json", {"schema_version": 1, "collection": m["id"], "version": m["version"], "icons": public})
    icon_proofs(path, m, font)
    return icon_family_readme(m, records)


def icon_family_readme(m, records):
    gray_symbols = any(record['tones'] for record in records)
    first = records[0]; ps = m["postscript_name"]
    examples = icon_html_examples(first, f'collection/{m["id"]}')
    contents = 'SVGs, PNGs, fonts' if gray_symbols else 'SVGs, fonts'
    sources = '\n'.join(f'- [{s["title"]}]({s["url"]}) — {s["rights"]} [Rights basis]({s["rights_url"]}).' for s in m["sources"])
    readme = f'''# {m["name"]}

{m["description"]}

![Historical scan beside the vector revival](specimens/preview.png)

**{len(records)} icon(s) · Version {m["version"]} · Artwork: MIT · Fonts: MIT or SIL OFL 1.1**

[SVG files](svg/) · [SVG sprite](web/icons.svg) · [OTF](fonts/{ps}.otf) · [TTF](fonts/{ps}.ttf) · [WOFF2](web/{ps}.woff2) · [Comparison and size proof](specimens/specimen.pdf) · [Icon manifest](icons.json) · [Changes](CHANGELOG.md)

{'[Three-tone SVGs](svg/multitone/) · [Three-tone sprite](web/icons-multitone.svg) · [Transparent three-tone PNGs](png/multitone/)' if gray_symbols else ''}

## Use in HTML

[Download the web bundle (ZIP)](downloads/{m["id"]}-web.zip), unzip it, and place
the extracted `collection` folder beside your HTML file. Keep its subfolders
together. The examples below then work as written; adjust the paths if you move
the folder elsewhere. The bundle contains {contents}, CSS, instructions
and license notices. No JavaScript or font installation is needed for SVG use.

'''
    if first['tones']:
        readme += f'''\
### Three-tone image — works from disk too

The individual SVG displays all three tones at their default strengths, with a
transparent background. Change `height` to resize it; the proportions are retained.

```html
{examples["image"]}
```

An `<img>` has its own colour context: page CSS cannot recolour its internal
regions. For a decorative image beside a text label, use `alt=""` instead.

### Three-tone sprite — customise every tone

Copy `web/icons-multitone.svg` and use the following complete example on an
HTTP(S) page served from the same origin as the sprite. It draws dark primary ink
and two strengths of red. Each colour and opacity can be changed independently.

```html
{examples["sprite"]}
```

Use the same secondary and tertiary colour and opacity for a two-tone appearance.
The defaults are primary 100%, secondary 55% and tertiary 25%; these are separate
vector regions, not a gradient. The tone assignments interpret the historical
impression. A transparent PNG of the default tones is also provided.

External SVG sprites can be blocked on `file://` pages. To customise tones on a
page opened from disk, open the individual SVG in a text editor, copy its complete
`<svg>…</svg>` markup into your HTML, and add `class="revival-cut"` to that SVG.
The same CSS above then applies to its inline paths. Keep its `viewBox` and paths.
The gallery itself uses inline SVG so its previews work directly from disk.

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts. Standard icon fonts show
the solid artwork; use the SVG examples above for three-tone artwork.
'''
    else:
        readme += f'''\
### Monochrome image

The SVG has a transparent background. Set its height to scale it proportionally.
Use `alt=""` for a decorative image beside a text label.

```html
{examples["image"]}
```

### Monochrome sprite

Serve the HTML and the sprite from the same website. Set the CSS `color`
property to change the ink. For a local file, use the individual SVG above.

```html
{examples["sprite"]}
```

### Monochrome icon font

Copy the whole `web/` folder, including CSS and webfonts.
'''
    readme += f'''
```html
{examples["font"]}
```

The example hides a decorative icon from screen readers and supplies visible
text. For an icon that conveys meaning on its own, use `role="img"` and an
`aria-label` instead of `aria-hidden`. Font size and colour use ordinary CSS.

Install the OTF or TTF for desktop use. The manifest lists each icon's Private Use
codepoint and recommended minimum display size. These codepoints are not ordinary
text characters; IDs and codepoints are permanent within this collection.
The example above uses U+{first["codepoint"]} and is recommended from
{first["recommended_min_px"]} px. The 16–192 pt proofs show how detail holds up at different sizes.
Keep the included LICENSE with redistributed assets.

{font_license_readme()}

## Evidence and editing

**Foundry:** {m["foundry"]}

**Designer:** {m["designer"]}

**Observed:** {m["observed"]}

**Interpreted or new:** {m["reconstructed"]}

{sources}

{m["copyright"]}. Historical public-domain material retains its status.
Read [the method](source/METHOD.md), [inventory](source/inventory.json) and
[icon workflow](../../docs/ICONS.md). The canonical master is `source/font.ttx`;
SVGs, sprite, fonts and manifests are generated from it with glyph edits applied.

```sh
python scripts/fontrevival.py build {m["id"]}
python scripts/fontrevival.py sizecheck {m["id"]}
python scripts/fontrevival.py check {m["id"]}
python scripts/fontrevival.py glyph {m["id"]} {first["glyph"]}
```
'''
    if m.get('sprite_max_bytes'):
        readme += ('\n## Sprite files\n\nThe sprites span numbered SVG files in `web/`. '
                   'Each icon’s manifest entry and gallery example names the file containing it. '
                   'Keep all sprite files together when distributing the collection.\n')
    return readme


def partition_zip_files(files, limit):
    """Group complete entries below a ZIP size limit; never split an asset."""
    def compressed_size(item):
        name, source = item
        data = source.read_bytes() if isinstance(source, Path) else source
        compressor = zlib.compressobj(9, zlib.DEFLATED, -15)
        size = len(compressor.compress(data) + compressor.flush()) + 76 + 2 * len(name.encode())
        return name, source, size

    groups, current, used = [], {}, 22
    # zlib releases the GIL. Bound memory/CPU use and consume results in the
    # original sorted order so parallel compression cannot change ZIP grouping.
    with ThreadPoolExecutor(max_workers=4) as workers:
        for name, source, size in workers.map(compressed_size, sorted(files.items())):
            if size + 22 > limit:
                raise ValueError(f'{name}: a single download asset exceeds the ZIP part limit.')
            if current and used + size > limit:
                groups.append(current)
                current, used = {}, 22
            current[name] = source
            used += size
    if current:
        groups.append(current)
    return groups


def build_icon_download(path, m):
    """Ship a self-contained web folder with the same paths as the gallery examples."""
    base = f'collection/{m["id"]}'
    with TTFont(path / "fonts" / f'{m["postscript_name"]}.otf') as font:
        first = gallery_icon_records(path, m | {'icons': m['icons'][:1]}, font)[0]
    example = icon_html_examples(first, base)
    sprite_tip = ("Set each region's colour and\nopacity independently. Use matching secondary and tertiary values for two tones."
                  if first['tones'] else "Use the CSS `color` property to choose the ink.")
    readme = f'''# {m["name"]} — Web bundle

Unzip this download and place the extracted `collection` folder beside your HTML
file. Keep its subfolders together. The examples below then work as written;
adjust their paths if you put the folder elsewhere.

## SVG image

```html
{example["image"]}
```

## SVG sprite with custom colours

Serve the HTML and assets from the same website. {sprite_tip}

```html
{example["sprite"]}
```

## Monochrome icon font

```html
{example["font"]}
```

The font uses the solid artwork.{' SVG provides the three-tone version.' if first['tones'] else ''}
Keep `collection/{m["id"]}/LICENSE` with the assets when redistributing them.
{m["copyright"]}. Artwork and CSS use MIT. Fonts are available under your choice
of MIT or SIL OFL 1.1 (`MIT OR OFL-1.1`), with no Reserved Font Names.
The license texts and scope are in `collection/{m["id"]}/LICENSE`,
`collection/{m["id"]}/OFL.txt` and `collection/{m["id"]}/FONT-LICENSES.txt`.
'''
    if m.get('font_delivery_note'):
        readme += '\n' + m['font_delivery_note'] + '\n'
    files = {"README.md": readme.encode()}
    for folder in ("svg", "png", "fonts", "web"):
        for file in sorted((path / folder).rglob("*")):
            if file.is_file():
                files[f'{base}/{file.relative_to(path).as_posix()}'] = file
    for name in (*LICENSE_FILES, "icons.json"):
        files[f"{base}/{name}"] = path / name
    archive = path / "downloads" / f'{m["id"]}-web.zip'
    archive.parent.mkdir(exist_ok=True)
    limit = m.get('web_bundle_max_bytes')
    if limit:
        files['README.md'] = ('Download every numbered ZIP part and extract them into the same folder. '
                              'Together they form the complete web bundle.\n\n' + readme).encode()
        common = {key: files.pop(key) for key in
                  ['README.md', *[f'{base}/{name}' for name in LICENSE_FILES], f'{base}/icons.json']}
        # Reserve more than the uncompressed common entries and ZIP headers.
        overhead = sum(len(v.read_bytes() if isinstance(v, Path) else v) + 1024 for v in common.values())
        groups = [common | group for group in partition_zip_files(files, limit - overhead)]
    else:
        groups = [files]
    def write_part(item):
        number, entries = item
        destination = archive if number == 1 else archive.with_name(f'{m["id"]}-web-{number}.zip')
        with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as bundle:
            for name, data in sorted(entries.items()):
                info = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                options = {'compresslevel': 9} if limit else {}
                bundle.writestr(info, data.read_bytes() if isinstance(data, Path) else data, **options)
        if limit and destination.stat().st_size > limit:
            raise ValueError(f'{destination}: ZIP part exceeds its recorded limit.')
        return {'file': destination.name, 'bytes': destination.stat().st_size}

    # Each part is an independent ordinary ZIP. Keep its entry order, headers
    # and compression settings unchanged, and return parts in numeric order.
    with ThreadPoolExecutor(max_workers=min(4, len(groups))) as workers:
        parts = list(workers.map(write_part, enumerate(groups, 1)))
    if limit:
        write_json(path / 'downloads/bundles.json', {'parts': parts,
                   'instructions': 'Download every part and extract them into the same folder.'})
    return parts


def verify_reusable_icon_artwork(path, m):
    """Allow font-only revisions to reuse artwork from a checked prior build."""
    if m.get('kind') != 'icons' or m.get('font_export_glyphs') != 'encoded':
        raise ValueError('Artwork reuse requires an encoded-only icon family.')
    catalog = json.loads((ROOT / 'icons.json').read_text())
    plates = catalog.get('plates', catalog['collections'])
    previous = next((entry for entry in plates if entry['id'] == m['id']), {})
    baseline = {key: value for key, value in previous.items()
                if key not in ('version', 'characters', 'glyphs', 'web_bundle_parts')}
    # A gallery may expand a foundry name. Its credit fingerprint still has
    # to match the exact unexpanded wording used for the artwork and proofs.
    current = gallery_credits(m) if 'credit_sha256' in baseline else m
    if baseline != {key: value for key, value in current.items() if key != 'version'}:
        raise ValueError('Artwork metadata changed; run a full build before reusing artwork.')
    expected = dict(line.split('  ', 1)[::-1] for line in (path / 'SHA256SUMS.txt').read_text().splitlines())
    def artwork_input_or_output(name):
        return (name == 'source/font.ttx' or name.startswith(('source/glyphs/', 'svg/', 'png/'))
                or name.startswith('web/icons') and name.endswith('.svg'))
    old_names = {name for name in expected if artwork_input_or_output(name)}
    files = {file.relative_to(path).as_posix(): file for file in family_files(path)
             if artwork_input_or_output(file.relative_to(path).as_posix())}
    if not old_names or old_names != files.keys():
        raise ValueError('Artwork file inventory changed; run a full build.')
    for name, file in files.items():
        if digest(file) != expected[name]:
            raise ValueError(f'{name}: artwork input or output changed; run a full build.')


def build_family(path, reuse_artwork=False):
    m = metadata(path)
    if reuse_artwork:
        verify_reusable_icon_artwork(path, m)
    font = load_source(path, m, encoded_only=m.get('font_export_glyphs') == 'encoded')
    for sub in ("fonts", "web", "specimens"):
        (path / sub).mkdir(exist_ok=True)
    ps = m["postscript_name"]
    approximations = truetype_approximations(path, font)
    from font_parts import load_parts
    decompositions = load_parts(path, font)
    delivery = font_delivery_master(font, m, approximations, decompositions)
    delivery.save(path / "fonts" / f"{ps}.otf")
    keep_origins = m.get("kind") == "icons" or m.get("preserve_truetype_origins", False)
    engraved = m.get("preserve_engraved_rules", False)
    ttf = to_truetype(delivery, preserve_origins=keep_origins, approximations=approximations,
                      preserve_rules=engraved)
    ttf.save(path / "fonts" / f"{ps}.ttf")
    # Some browsers apply automatic hinting even when the TrueType program
    # requests otherwise. Keep fine engraving in the same CFF as the OTF.
    webfont = copy.deepcopy(delivery) if engraved else ttf
    for flavor in ("woff", "woff2"):
        webfont.flavor = flavor
        webfont.save(path / "web" / f"{ps}.{flavor}")
    (path / "web" / "font.css").write_text(
        f'@font-face {{\n  font-family: "{m["name"]}";\n'
        f'  src: url("./{ps}.woff2") format("woff2"),\n'
        f'       url("./{ps}.woff") format("woff");\n'
        '  font-style: normal;\n  font-weight: 400;\n  font-display: swap;\n}\n')
    stats = {"characters": len(font.getBestCmap()), "glyphs": len(font.getGlyphOrder())}
    if m.get("kind") == "icons":
        readme = build_icons(path, m, font, reuse_artwork=reuse_artwork)
    else:
        specimen(path, m)
        source_review(path, m)
        readme = family_readme(m, stats)
    write_family_documents(path, m, readme, bool(approximations))
    print(f'Built {m["id"]} {m["version"]}: {stats["characters"]} characters, {stats["glyphs"]} glyphs')
    return m | stats


def write_family_documents(path, m, readme, has_approximations=False):
    """Generate documentation, downloads and checksums after artwork review."""
    if (path / 'source/font-parts.json').exists():
        readme += ('\n## Detailed icon fonts\n\n'
                   'The densest engravings use default OpenType `ccmp` shaping to assemble '
                   'registered outline pieces. Each icon keeps one character code and its original advance width. '
                   'This retains fine engraved detail while keeping each piece within renderer limits. '
                   'Keep OpenType shaping enabled. Software that draws glyphs without shaping uses a simplified '
                   'compatibility outline; use the SVG for full detail in those applications. '
                   'The source manifest records each piece and the canonical drawing it belongs to.\n')
    elif has_approximations:
        full_formats = ('SVG and the editable CFF master' if m.get('otf_uses_truetype_approximations')
                        else 'OTF, SVG and the editable CFF master')
        compact_formats = ('OTF, TTF and webfonts' if m.get('otf_uses_truetype_approximations')
                           else 'TTF and webfonts')
        readme += ('\n## Detailed engravings and font limits\n\n'
                   f'{full_formats} retain the full outlines. '
                   f'The {compact_formats} use reviewed approximations for outlines exceeding '
                   'font renderer limits. Their measurements and master fingerprints are recorded in '
                   '`source/truetype-glyphs/`; see `source/METHOD.md` for display-size review.\n')
        if m.get('font_delivery_note'):
            readme += '\n' + m['font_delivery_note'] + '\n'
    for name in LICENSE_FILES:
        shutil.copyfile(ROOT / name, path / name)
    if m.get("kind") == "icons":
        parts = build_icon_download(path, m)
        if len(parts) > 1:
            readme = readme.replace(f'[Download the web bundle (ZIP)](downloads/{m["id"]}-web.zip)',
                                   '[Download all web bundle parts](#web-bundle-parts)')
            readme += '\n## Web bundle parts\n\nDownload every part and extract them into the same folder.\n\n'
            readme += '\n'.join(f'- [ZIP part {i}](downloads/{part["file"]}) — {part["bytes"] / 1e6:.1f} MB'
                                 for i, part in enumerate(parts, 1)) + '\n'
    (path / "README.md").write_text(readme)
    (path / "SHA256SUMS.txt").write_text(checksums(path))


def site_header(current, prefix=''):
    """One header for the typeface index, icon index and individual icons."""
    template = (ROOT / 'site/header.template.html').read_text()
    for token, replacement in {'@@PREFIX@@': prefix,
                               '@@TYPEFACES_CURRENT@@': ' aria-current="page"' if current == 'typefaces' else '',
                               '@@ICONS_CURRENT@@': ' aria-current="page"' if current == 'icons' else ''}.items():
        template = template.replace(token, replacement)
    return template.rstrip()


def site_ornament_outputs(collections):
    """Reuse the original artwork as small, cacheable SVGs in the site palette."""
    selected = {'boston-1889-p258-word-11-2': ('site/header-ornaments/ribbon-left.svg', True),
                'boston-1889-p258-word-11-6': ('site/header-ornaments/ribbon-right.svg', True),
                'boston-1889-p258-word-20-1': ('site/header-ornaments/terminal-left.svg', True),
                'boston-1889-p258-word-20-5': ('site/header-ornaments/terminal-right.svg', True),
                'boston-1889-p271-2519': ('site/field-manicule.svg', False)}
    css = (ROOT / 'site/shared.css').read_text()
    palette = dict(re.findall(r'--(red|ink|muted):\s*(#[0-9a-fA-F]{6})', css))
    colours = dict(zip(('primary', 'secondary', 'tertiary'), (palette['red'], palette['ink'], palette['muted'])))
    style = ';'.join(f'--fr-{role}-color:{colour};--fr-{role}-opacity:1' for role, colour in colours.items())
    outputs = {}
    for _, records in collections:
        for record in records:
            if record['id'] not in selected:
                continue
            filename, multitone = selected[record['id']]
            # Crop the font's empty sidebearings for layout; preserve every path.
            bounds = BoundsPen(None)
            for layer in record['tones'] if multitone else [record]:
                parse_path(layer['path'], bounds)
            x0, y0, x1, y1 = bounds.bounds
            viewbox = f'{x0:g} {-y1:g} {x1 - x0:g} {y1 - y0:g}'
            artwork_style = style if multitone else f'color:{palette["muted"]}'
            format_name = 'three-tone' if multitone else 'monochrome'
            outputs[filename] = (
                f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" style="{artwork_style}">\n'
                f'<title>{html.escape(record["name"])} — {format_name}</title>\n'
                f'<metadata>{COPYRIGHT_NOTICE}; MIT. Generated from {record["id"]}; site palette.</metadata>\n'
                + (multitone_artwork(record) if multitone else icon_artwork(record)) + '\n</svg>\n')
    return outputs


def site_preview_outputs(collections):
    """Render the shared link preview from existing tone paths and site colours."""
    record = next((record for _, records in collections for record in records
                   if record['id'] == 'baltimore-1832-p161-225'), None)
    if record is None:
        return {}
    from outline_raster import rasterize
    from PIL.PngImagePlugin import PngInfo

    css = (ROOT / 'site/shared.css').read_text()
    palette = dict(re.findall(r'--(paper|red|ink|muted):\s*(#[0-9a-fA-F]{6})', css))
    colours = dict(zip(('primary', 'secondary', 'tertiary'),
                       (palette['ink'], palette['red'], palette['muted'])))
    bounds = BoundsPen(None)
    for layer in record['tones']:
        parse_path(layer['path'], bounds)
    x0, y0, x1, y1 = bounds.bounds
    width, height, margin = 1200, 630, 60
    scale = min((width - 2 * margin) / (x1 - x0), (height - 2 * margin) / (y1 - y0))
    origin = (width / 2 - scale * (x0 + x1) / 2,
              height / 2 + scale * (y0 + y1) / 2)
    preview = Image.new('RGB', (width, height), palette['paper'])
    for layer in record['tones']:
        mask = rasterize(layer['path'], width, height, scale, origin)
        # Three solid site colours replace the artwork's default black opacities.
        preview.paste(colours[layer['role']], (0, 0), mask)
    info = PngInfo()
    info.add_text('Copyright', COPYRIGHT_NOTICE + '; MIT')
    info.add_text('Source', record['id'] + '; Baltimore specimen (1832), PDF page 161')
    buffer = io.BytesIO()
    preview.save(buffer, format='PNG', pnginfo=info)
    return {'site/social-preview.png': buffer.getvalue()}


def site_favicon_outputs():
    """Outline the registered Erebus/Hades FR so favicons need no font loading."""
    from fontTools.pens.transformPen import TransformPen

    palette = dict(re.findall(r'--(paper|red|muted):\s*(#[0-9a-fA-F]{6})',
                              (ROOT / 'site/shared.css').read_text()))
    layers = []
    bounds = BoundsPen(None)
    for family, colour in [('hades', 'muted'), ('erebus', 'red')]:
        file = ROOT / 'collection' / f'{family}-1894' / 'fonts' / f'{family.title()}1894-Regular.otf'
        if not file.exists():
            return {}
        with TTFont(file) as font:
            glyphs, cmap = font.getGlyphSet(), font.getBestCmap()
            pen = SVGPathPen(glyphs)
            x, previous = 0, None
            for character in 'FR':
                name = cmap[ord(character)]
                if previous and 'kern' in font:
                    x += sum(table.kernTable.get((previous, name), 0)
                             for table in font['kern'].kernTables if table.version == 0 and table.coverage & 1)
                glyphs[name].draw(TransformPen(pen, (1, 0, 0, 1, x, 0)))
                x += font['hmtx'][name][0]
                previous = name
            path = pen.getCommands()
            parse_path(path, bounds)
            layers.append((family, palette[colour], path))
    x0, y0, x1, y1 = bounds.bounds
    scale = min(56 / (x1 - x0), 56 / (y1 - y0))
    ox, oy = 32 - scale * (x0 + x1) / 2, 32 + scale * (y0 + y1) / 2
    paths = ''.join(f'<path data-font="{family}-1894" fill="{colour}" d="{path}"/>'
                    for family, colour, path in layers)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">\n'
           f'<title>Font Revival</title><desc>FR in Erebus over Hades. {COPYRIGHT_NOTICE}; MIT.</desc>\n'
           f'<rect width="64" height="64" rx="6" fill="{palette["paper"]}"/>\n'
           f'<g transform="matrix({scale} 0 0 {-scale} {ox} {oy})">{paths}</g>\n</svg>\n')
    raster = Image.new('RGBA', (256, 256))
    ImageDraw.Draw(raster).rounded_rectangle((0, 0, 255, 255), radius=24, fill=palette['paper'])
    from outline_raster import rasterize
    for _, colour, path in layers:
        raster.paste(colour, (0, 0), rasterize(path, 256, 256, scale * 4, (ox * 4, oy * 4)))
    buffer = io.BytesIO()
    raster.resize((64, 64), Image.Resampling.LANCZOS).save(
        buffer, format='ICO', sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
    return {'site/favicon.svg': svg, 'site/favicon.ico': buffer.getvalue()}


def catalog_outputs():
    """Render a catalog into memory for callers that need a complete mapping."""
    return dict(iter_catalog_outputs())


def text_source_coverage(metadata):
    rows = ''.join(f'<dt>{label}</dt><dd>{html.escape(metadata[key])}</dd>' for key, label in
                   (('observed', 'Observed in specimens'), ('reconstructed', 'Reconstructed forms')))
    return f'<details class="type-source-coverage"><summary>Historical source coverage</summary><dl>{rows}</dl></details>'


def gallery_credits(m):
    """Expand older credits for readers without editing source identifiers or URLs."""
    fields = {'foundry', 'observed', 'notes', 'character_set_notes', 'source_label',
              'source_location', 'title', 'rights'}

    def expand(item):
        result = item.copy()
        for key, value in item.items():
            if key in fields and isinstance(value, str) and 'ATF' in value:
                text = re.sub(r'(?<![\w/-])ATF(?![\w/-])', 'American Type Founders Company', value)
                result[key] = text
            elif key in ('icons', 'sources') and isinstance(value, list):
                result[key] = [expand(entry) for entry in value]
            elif key in ('catalogue_location', 'revival') and isinstance(value, dict):
                result[key] = expand(value)
        return result

    display = expand(m)
    if display == m:
        return m
    if m.get('kind') == 'icons':
        # Version increments alone can reuse the original artwork.
        original = {k: v for k, v in m.items() if k != 'version'}
        raw = json.dumps(original, sort_keys=True, ensure_ascii=False).encode()
        display['credit_sha256'] = hashlib.sha256(raw).hexdigest()
    return display


def gallery_title(m, profile, cmap):
    """Return the display name and whether this face can set the entire line."""
    # The credit immediately above the title already gives the year and foundry.
    name = m["name"].removesuffix(f' {m["year"]}')
    company = "American Type Founders Company"
    if company in m["foundry"]:
        name = name.removeprefix(company + " ")

    style = profile.get("gallery_title")
    if style == "neutral":
        return name, False

    # Several Roman series have figures but no full stop.
    label = name if ord(".") in cmap else name.replace("No. ", "No ")
    if style != "capitals" and all(ord(char) in cmap for char in label):
        return label, True
    # An alphabet of standalone initials is seldom legible as a line of type.
    initials = all(chr(code).isupper() or chr(code).isspace() for code in cmap)
    if (style == "capitals" or not initials) and all(ord(char) in cmap for char in label.upper()):
        return label.upper(), True
    return name, False


def gallery_title_scale(font, title):
    """Match visible capitals across revivals with different em sizes and metrics."""
    glyphs, cmap = font.getGlyphSet(), font.getBestCmap()
    heights = []
    for char in sorted(set(title)):
        if char.isupper():
            pen = BoundsPen(glyphs)
            glyphs[cmap[ord(char)]].draw(pen)
            if pen.bounds:
                heights.append(pen.bounds[3] - pen.bounds[1])
    cap_height = median(heights) if heights else 0
    return round(0.7 * font["head"].unitsPerEm / cap_height, 4) if cap_height else 1


def gallery_face(m, *, retry=False):
    """Allow one fresh request if a specimen font fails during the gallery's initial load."""
    url = f'collection/{m["id"]}/web/{m["postscript_name"]}.woff2'
    source = f'url("{url}") format("woff2")'
    if retry:
        source += f',url("{url}?retry=1") format("woff2")'
    return f'@font-face{{font-family:"{m["id"]}";src:{source};font-display:swap}}'


def iter_catalog_outputs(*, source_exists=Path.is_file):
    """Render the catalog one output at a time without modifying the collection."""
    entries, icon_collections = [], []
    cards, styles = [], []
    for path in families():
        m = gallery_credits(metadata(path, source_exists=source_exists))
        with TTFont(path / "fonts" / f'{m["postscript_name"]}.otf') as font:
            m = m | {"characters": len(font.getBestCmap()), "glyphs": len(font.getGlyphOrder())}
            if m.get("kind") == "icons":
                if m.get('web_bundle_max_bytes'):
                    m = m | {'web_bundle_parts': json.loads((path / 'downloads/bundles.json').read_text())['parts']}
                icon_collections.append((m, m["icons"]))
                continue
            profile = proof_profile(path)
            title, native = gallery_title(m, profile, font.getBestCmap())
            title_style = ""
            title_credit = ""
            if native:
                scale = gallery_title_scale(font, title)
                title_style = f' style="font-family:\'{m["id"]}\',serif;--title-scale:{scale}"'
            else:
                title_credit = '<span class="title-credit">Name set in Scotch Roman No. 17</span>'
        entries.append(m)
        e = {key: html.escape(str(value), quote=True) for key, value in m.items() if isinstance(value, (str, int))}
        base = f'collection/{m["id"]}'
        styles.append(gallery_face(m, retry=True))
        links = " ".join(f'<a download href="{base}/{folder}/{m["postscript_name"]}.{ext}">{ext.upper()} <span aria-hidden="true">↗</span></a>'
                         for folder, ext in [("fonts", "otf"), ("fonts", "ttf"), ("web", "woff2")])
        sample_direction = ' dir="auto"' if profile.get("specimen_direction") == "rtl" else ""
        cards.append(f'''<article class="font-card" id="{m["id"]}">
  <div class="card-meta"><span>{e["year"]} / {e["foundry"]}</span>{title_credit}<span>{len(entries):02d}</span></div>
  <h2 aria-label="{e["name"]}"{title_style}>{html.escape(title)}</h2>
  <p class="description">{e["description"]}</p>
  <div class="type-sample"{sample_direction} style="font-family:'{m["id"]}',serif" data-default="{e["sample_text"]}">{e["sample_text"]}</div>
  <p class="coverage">{m["characters"]} characters{ ' · Capitals only' if m.get('character_style') == 'capitals-only' else ''} · Regular · v{e["version"]}</p>
  {text_source_coverage(m)}
  <div class="downloads">{links}<a href="{base}/specimens/specimen.pdf">Specimen PDF ↗</a><a href="https://github.com/fontrevival/font-revival/tree/main/{base}">Sources ↗</a></div>
</article>''')
    catalog = json.dumps({"schema_version": 1, "families": entries}, indent=2, ensure_ascii=False) + "\n"
    template = (ROOT / "site" / "index.template.html").read_text()
    for token, replacement in {"@@FONT_CSS@@": "\n".join(styles), "@@SITE_CSS@@": (ROOT / "site/shared.css").read_text(), "@@SITE_HEADER@@": site_header('typefaces'), "@@CARDS@@": "\n".join(cards), "@@COUNT@@": str(len(entries))}.items():
        template = template.replace(token, replacement)
    brand_styles = [gallery_face(m) for m in entries if m["id"] in
                    ("quaint-gothic-1894", "erebus-1894", "hades-1894", "remington-1888")]
    yield "catalog.json", catalog
    yield "index.html", template
    yield from site_favicon_outputs().items()
    yield from iter_icon_catalog_outputs(icon_collections, brand_styles, load_artwork=True)


def icon_specimen_sections(m, record, taxonomy):
    """Resolve historical headings independently of shared browsing categories."""
    sections = []
    location = record.get('catalogue_location', record)
    for section in taxonomy['sections']:
        if section['collection'] != m['id']:
            continue
        page_key = 'pdf_page' if 'pdf_pages' in section else 'printed_page'
        if location[page_key] not in section[page_key + 's']:
            continue
        if 'icons' in section and record['id'] not in section['icons']:
            continue
        if 'specimen_prefixes' in section and not any(record['specimen_number'].startswith(p) for p in section['specimen_prefixes']):
            continue
        if 'tags_any' in section and not set(record['tags']).intersection(section['tags_any']):
            continue
        sections.append(section)
    return sections


def icon_navigation(m, record, taxonomy):
    """Match subjects across collections without changing source records or IDs."""
    tags = set(record['tags'])
    default_kind = 'initials' if 'ornamental initial' in tags else 'type-sorts' if 'historic type sort' in tags else 'cuts'
    kind = taxonomy['collections'].get(m['id'], {}).get('type', default_kind)
    sections = icon_specimen_sections(m, record, taxonomy)
    section_ids = {s['id'] for s in sections}
    def matches(rule):
        return (('types' not in rule or kind in rule['types'])
                and ('sections' not in rule or section_ids.intersection(rule['sections']))
                and ('icons' not in rule or record['id'] in rule['icons'])
                and record['id'] not in rule.get('icons_none', ())
                and ('tags_any' not in rule or tags.intersection(rule['tags_any']))
                and not tags.intersection(rule.get('tags_none', [])))
    categories = [c for c in taxonomy['categories'] if any(matches(r) for r in c['selectors'])]
    return kind, categories


def icon_browse_fonts(collections):
    """Subset only encoded monochrome art, with lazy Unicode ranges per 96 icons."""
    from fontTools import subset
    outputs, css = {}, [f'/* {COPYRIGHT_NOTICE}; CSS: MIT. Browsing fonts: {FONT_LICENSE}. See {FONT_LICENSE_URL}. */']
    for m, records in collections:
        source = ROOT / 'collection' / m['id'] / 'fonts' / f'{m["postscript_name"]}.ttf'
        for start in range(0, len(records), 96):
            codepoints = sorted({int(r['codepoint'], 16) for r in records[start:start + 96]})
            # A family's first available font must contain a space to supply
            # its line metrics. Without it, browsers use fallback-font metrics
            # even while drawing the correct Private Use glyphs.
            if start == 0:
                codepoints.insert(0, 32)
            with TTFont(source, recalcTimestamp=False, cfg=FONT_CONFIG) as font:
                upm = font['head'].unitsPerEm
                ascent = 100 * font['hhea'].ascent / upm
                descent = -100 * font['hhea'].descent / upm
                options = subset.Options()
                options.name_IDs += [13, 14]
                selected = subset.Subsetter(options=options)
                selected.populate(unicodes=codepoints)
                selected.subset(font)
                font.flavor = 'woff2'
                data = io.BytesIO(); font.save(data)
            filename = f'{m["id"]}-{start // 96:03d}.woff2'
            outputs[f'site/icon-fonts/{filename}'] = data.getvalue()
            ranges = ','.join(f'U+{cp:X}' for cp in codepoints)
            # Use the same TrueType outlines as the released webfont, with an
            # explicit baseline matching the SVG frame across browsers.
            css.append(f'@font-face{{font-family:"browse-{m["id"]}";src:url("{filename}") format("woff2");font-weight:400;font-style:normal;font-display:block;ascent-override:{ascent:.8f}%;descent-override:{descent:.8f}%;line-gap-override:0%;unicode-range:{ranges}}}')
    outputs['site/icon-fonts/icons.css'] = '\n'.join(css) + '\n'
    return outputs


def icon_font_span(m, record):
    # The browse font and SVG share a one-em frame. Only wide sorts need
    # their horizontal advance to limit the preview inside a narrow column.
    ratio = record['aspect_ratio']
    advance = f';--icon-advance:{ratio:.8f}'.rstrip('0').rstrip('.') if ratio > 1 else ''
    return (f'<span class="grid-icon" aria-hidden="true" style="font-family:\'browse-{m["id"]}\'{advance}">'
            f'&#x{record["codepoint"]};</span>')


def foundry_filter_url(foundry, plate=None, prefix=''):
    query = f'collection={foundry}'
    if plate:
        query += f'&amp;plate={plate}'
    return f'{prefix}icons.html?{query}#collection'


def foundry_download_links(foundry):
    downloads = foundry['downloads']
    parts = downloads['parts']
    archives = []
    for number, part in enumerate(parts, 1):
        label = 'Foundry collection ZIP' if len(parts) == 1 else f'Foundry ZIP {number} of {len(parts)}'
        archives.append(f'<a href="{part["url"]}">{label}</a>')
    archives.append(f'<a href="{downloads["manifest"]}">Archive manifest</a>')
    return ' '.join(archives)


def foundry_directory(collections, plate_labels):
    cards = []
    for foundry in collections:
        key = foundry['id']
        members = foundry['plates']
        count = foundry['icon_count']
        noun = 'icon' if count == 1 else 'icons'
        plates = ''.join(f'<li><a href="{foundry_filter_url(key, member)}">'
                          f'{html.escape(plate_labels[member])}</a></li>' for member in members)
        cards.append(f'''<article class="foundry-card" id="foundry-{key}">
  <h3>{html.escape(foundry['name'])}</h3>
  <p>{html.escape(foundry['description'])}</p>
  <div class="foundry-links"><a href="{foundry_filter_url(key)}">Browse {count:,} {noun}</a>{foundry_download_links(foundry)}</div>
  <details><summary>{len(members)} {'plate' if len(members) == 1 else 'plates'}</summary><ul>{plates}</ul></details>
</article>''')
    return '\n'.join(cards)


def icon_detail(m, r, sections, foundry=None):
    base = f'../collection/{m["id"]}'
    title = html.escape(r['name'], quote=True)
    examples = icon_html_examples(r, f'collection/{m["id"]}')
    tags = ''.join(f'<li>{html.escape(tag)}</li>' for tag in r['tags'])
    section_links = ''.join(f'<a href="../icons.html?section={s["id"]}#collection">{html.escape(s["label"])}</a>' for s in sections)
    ps = m['postscript_name']
    links = ' '.join(f'<a download href="{base}/{folder}/{ps}.{ext}">{ext.upper()}</a>'
                     for folder, ext in (("fonts", "otf"), ("fonts", "ttf"), ("web", "woff2")))
    tone_preview = (f'<figure><div class="art"><svg data-icon-format="multitone" role="img" aria-label="{title} — three-tone" viewBox="{r["viewBox"]}" style="width:{r["aspect_ratio"]:.6f}em;height:1em">{multitone_artwork(r)}</svg></div><figcaption>Three-tone SVG</figcaption></figure>' if r['tones'] else '')
    tone_links = (f'<a download href="{base}/svg/multitone/{r["id"]}.svg">Three-tone SVG</a><a download href="{base}/png/multitone/{r["id"]}.png">Three-tone PNG</a><a download href="{base}/web/{r.get("_tone_sprite_file", "icons-multitone.svg")}">Three-tone sprite</a>' if r['tones'] else '')
    image_title = 'Three-tone image' if r['tones'] else 'Monochrome image'
    image_description = ('This displays all three tones with a transparent background.' if r['tones'] else 'This displays the monochrome artwork with a transparent background.')
    sprite_tip = ('This complete example uses dark primary ink and two strengths of red. Each region has an independent colour and opacity; set the secondary and tertiary values alike for a two-tone appearance.'
                  if r['tones'] else 'Set the CSS <code>color</code> property to change the ink.')
    comparison = ('three-tone and monochrome vector revivals' if r['tones'] else 'monochrome vector revival')
    delivery_note = (f'  <p>{html.escape(m["font_delivery_note"])}</p>\n' if m.get('font_delivery_note') else '')
    source = m['sources'][r['source_index']]
    source_label = r.get('source_label', source['title'])
    source_page = ''
    if r['pdf_page'] is None:
        location = r['source_location'].rstrip()
        if location.rstrip('.') != source_label.rstrip('.'):
            if not location.endswith(('.', '?', '!', '…')):
                location += '.'
            source_page = f'  <p>{html.escape(location)}</p>\n'
    elif r['printed_page'] is None:
        folio = icon_folio(m, r)
        caption = f'printed p. {folio}' if folio is not None else 'unnumbered leaf'
        source_page = f'  <p>Specimen PDF page {r["pdf_page"]} ({caption}).</p>\n'
    source_page += (f'  <p class="source-citation"><a href="{html.escape(source["url"], quote=True)}">'
                    f'{html.escape(source_label)}</a></p>\n')
    if catalogue := r.get('catalogue_location'):
        witness = m['sources'][catalogue['source_index']]
        source_page += (f'  <p class="source-citation">Catalogue reference · '
                        f'<a href="{html.escape(witness["url"], quote=True)}">'
                        f'{html.escape(witness["title"])}</a></p>\n')
    bundle_links = f'<a download href="{base}/downloads/{m["id"]}-web.zip">Download web bundle (ZIP)</a>'
    images = 'SVGs, PNGs' if r['tones'] else 'SVGs'
    bundle_instruction = f'<a download href="{base}/downloads/{m["id"]}-web.zip">Download the web bundle (ZIP)</a>, unzip it, then place the extracted <code>collection</code> folder beside your HTML file. Keep its subfolders together. The examples below will then work as written; adjust the paths if you put the folder elsewhere. The bundle includes the {images}, fonts, CSS, instructions and license notices.'
    if len(m.get('web_bundle_parts', [])) > 1:
        bundle_links = ' '.join(f'<a download href="{base}/downloads/{part["file"]}">Web bundle ZIP {i} of {len(m["web_bundle_parts"])}</a>'
                                for i, part in enumerate(m['web_bundle_parts'], 1))
        bundle_instruction = ('Download every part: ' + bundle_links + '. Extract all parts into the same folder, then place the '
                              f'<code>collection</code> folder beside your HTML file. Together the parts include all {images}, '
                              'fonts, CSS, instructions and license notices. Keep the subfolders together for these examples.')
    collection_links = ''
    foundry_downloads = ''
    if foundry:
        browse = foundry_filter_url(foundry['id'], prefix='../')
        plate = foundry_filter_url(foundry['id'], m['id'], '../')
        collection_links = (f'<a href="{browse}">{html.escape(foundry["name"])}</a>'
                            f'<a href="{plate}">{html.escape(m["name"])}</a>')
        foundry_downloads = f'  <div class="foundry-links foundry-downloads">{foundry_download_links(foundry)}</div>\n'
    return f'''<article class="icon-card" id="{r['id']}">
  <p class="card-meta icon-location">{collection_links}<span>{html.escape(specimen_label(r['specimen_number']))}</span></p>
  <h1>{title}</h1>
  <ul class="tags" aria-label="Themes and search terms">{tags}</ul>
  <div class="section-links">{section_links}</div>
{source_page}  <div class="tester controls">
    <div class="size-control"><label for="icon-size">ICON SIZE / <output id="size-output" for="icon-size">192</output> PX</label><input id="icon-size" type="range" min="16" max="320" value="192"></div>
    <div class="colour-control"><label for="icon-color">COLOUR</label><input type="color" id="icon-color" value="#24251f"></div>
  </div>
  <div class="renderings" role="group" aria-label="Formats for {title}">
{('    ' + tone_preview) if tone_preview else ''}
    <figure><div class="art"><svg data-icon-format="monochrome" role="img" aria-label="{title}" viewBox="{r['viewBox']}" style="width:{r['aspect_ratio']:.6f}em;height:1em">{icon_artwork(r)}</svg></div><figcaption>Monochrome SVG</figcaption></figure>
    <figure><div class="art" role="img" aria-label="{title}">{icon_font_span(m, r)}</div><figcaption>Monochrome icon font</figcaption></figure>
  </div>
{delivery_note}  <div class="downloads">{bundle_links}{tone_links}<a download href="{base}/svg/{r['id']}.svg">Monochrome SVG</a><a download href="{base}/web/{r.get("_sprite_file", "icons.svg")}">Monochrome sprite</a>{links}<a href="{base}/specimens/specimen.pdf">Comparison PDF</a><a href="{base}/font.json">Source record</a></div>
{foundry_downloads}  <details><summary>Use this icon in HTML</summary>
    <p>{bundle_instruction}</p>
    <h3>{image_title}</h3>
    <p>{image_description} Set the height; the width follows the original proportions.</p>
    <pre><code data-example="image">{html.escape(examples['image'])}</code></pre>
    <p>An image has its own colour context, so page CSS cannot recolour its internal regions. For a decorative image beside a text label, use <code>alt=""</code>.</p>
    <h3>{'Three-tone' if r['tones'] else 'SVG'} with your own colours</h3>
    <p>On an HTTP(S) page, load the sprite from the same site. {sprite_tip}</p>
    <pre><code data-example="sprite">{html.escape(examples['sprite'])}</code></pre>
    <h3>Monochrome icon font</h3>
    <p>Copy the whole <code>web/</code> folder, including CSS and webfonts. Font size and colour use ordinary CSS.{' The icon font draws the solid version; use SVG for three-tone artwork.' if r['tones'] else ''}</p>
    <pre><code data-example="font">{html.escape(examples['font'])}</code></pre>
    <p>The decorative font icon is hidden from screen readers and has a visible text label. An icon conveying meaning on its own needs <code>role="img"</code> and an <code>aria-label</code> instead of <code>aria-hidden</code>.</p>
  </details>
  <details><summary>Compare with the historical impression</summary><img class="comparison" loading="lazy" src="{base}/specimens/{r['id']}.png" alt="Historical scan beside the {comparison}"></details>
</article>'''


def icon_catalog_outputs(collections, brand_styles=()):
    return dict(iter_icon_catalog_outputs(collections, brand_styles))


def iter_icon_catalog_outputs(collections, brand_styles=(), *, load_artwork=False):
    from icon_foundries import README_START, group_icon_plates, readme_foundry_index

    taxonomy = json.loads((ROOT / 'site/icon-taxonomy.json').read_text())
    layouts = json.loads((ROOT / 'site/icon-layout.json').read_text())['icons']
    foundries, owner_by_plate = group_icon_plates((m | {'icons': records} for m, records in collections), ROOT)
    foundry_by_id = {f['id']: f for f in foundries}
    plate_labels = {m['id']: m['name'] for m, _ in collections}
    yield from icon_browse_fonts(collections).items()
    tiles, icons, seen = [], [], set()
    sections_used = {}
    detail_template = (ROOT / 'site/icon.template.html').read_text()
    detail_template = detail_template.replace('@@SITE_HEADER@@', site_header('icons', '../'))
    shared_css = (ROOT / 'site/shared.css').read_text()
    for m, records in collections:
        owner = owner_by_plate[m['id']]
        foundry = foundry_by_id[owner]
        if load_artwork:
            path = ROOT / 'collection' / m['id']
            with TTFont(path / 'fonts' / (m['postscript_name'] + '.otf')) as font:
                records = gallery_icon_records(path, m, font)
            yield from site_ornament_outputs([(m, records)]).items()
            yield from site_preview_outputs([(m, records)]).items()
        base = f'collection/{m["id"]}'
        for r in records:
            if r['id'] in seen:
                raise ValueError(f'Duplicate icon ID across collections: {r["id"]}')
            seen.add(r['id'])
            category, sections = icon_navigation(m, r, taxonomy)
            sections_used.update({s['id']: s for s in sections})
            public = public_icon(r)
            if r['id'] in layouts:
                public['layout'] = layouts[r['id']]
            if r['tones']:
                public['multitone'] = {'svg': f'{base}/svg/multitone/{r["id"]}.svg',
                                       'png': f'{base}/png/multitone/{r["id"]}.png',
                                       'sprite': f'{base}/web/{r.get("_tone_sprite_file", "icons-multitone.svg")}#{r["id"]}'}
            detail_path = f'icons/{r["id"]}.html'
            icons.append(public | {'collection': owner, 'plate': m['id'], 'type': category, 'sections': [s['id'] for s in sections],
                                  'page': detail_path, 'svg': f'{base}/svg/{r["id"]}.svg',
                                  'sprite': f'{base}/web/{r.get("_sprite_file", "icons.svg")}#{r["id"]}', 'css_class': f'fr-icon fr-{r["id"]}',
                                  'source': m['sources'][r['source_index']]})
            title = html.escape(r['name'], quote=True)
            search = html.escape(' '.join([r['name'], *r['tags'], m['name'], m['foundry'], foundry['name'], taxonomy['types'][category],
                                          *[s['label'] for s in sections],
                                          *[s['historical_heading'] for s in icon_specimen_sections(m, r, taxonomy)]]), quote=True)
            section_ids = ' '.join(s['id'] for s in sections)
            tiles.append(f'<a class="icon-tile" href="{detail_path}" aria-label="{title}" data-id="{r["id"]}" data-search="{search}" data-collection="{owner}" data-plate="{m["id"]}" data-type="{category}" data-section="{section_ids}"{ " hidden" if len(icons) > 96 else ""}>{icon_font_span(m, r)}<span class="tile-name" aria-hidden="true">{title}</span></a>')
            detail = detail_template
            formats = 'three-tone and monochrome SVGs' if r['tones'] else 'monochrome SVG'
            for token, replacement in {'@@TITLE@@': title, '@@DESCRIPTION@@': f'{title}: {formats}, icon fonts and HTML examples.',
                                       '@@ICON_DETAIL@@': icon_detail(m, r, sections, foundry),
                                       '@@SITE_CSS@@': shared_css.replace('url("collection/', 'url("../collection/'),
                                       '@@BRAND_FONTS@@': '\n'.join(brand_styles).replace('url("collection/', 'url("../collection/')}.items():
                detail = detail.replace(token, replacement)
            yield detail_path, detail
    def options(group, items):
        labels = []
        for key, label in items:
            count = sum(key in i['sections'] if group == 'section' else i[group] == key for i in icons)
            owner = f' data-owner="{owner_by_plate[key]}"' if group == 'plate' else ''
            labels.append(f'<label class="filter-option"{owner}><input type="checkbox" name="{group}" value="{key}"><span>{html.escape(label)}</span><small aria-hidden="true">{count:,}</small></label>')
        return '\n'.join(labels)
    type_options = options('type', [(k, v) for k, v in taxonomy['types'].items() if any(i['type'] == k for i in icons)])
    collection_options = options('collection', [(f['id'], f['name']) for f in foundries])
    plate_options = options('plate', sorted(plate_labels.items(), key=lambda plate: plate[1].casefold()))
    section_options = options('section', [(s['id'], s['label']) for s in sorted(sections_used.values(), key=lambda s: s['label'].lower())])
    filters = f'''<fieldset><legend>Type</legend><div class="filter-options">{type_options}</div></fieldset>
<details open data-label="Foundries"><summary>Foundries</summary><fieldset><legend class="sr-only">Foundries</legend><div class="filter-options">{collection_options}</div></fieldset></details>
<details id="plate-filters" data-label="Specimen plates" hidden><summary>Specimen plates</summary><fieldset><legend class="sr-only">Specimen plates</legend><div class="filter-options section-options">{plate_options}</div></fieldset></details>
<details data-label="Categories"><summary>Categories</summary><label class="sr-only" for="section-search">Find a category</label><input class="section-search" id="section-search" type="search" placeholder="Find a category" autocomplete="off"><fieldset><legend class="sr-only">Categories</legend><div class="filter-options section-options">{section_options}</div></fieldset></details>'''
    # Streamed input records lack measurements. The catalogue has the same
    # advance and codepoint that were used to render the first tile.
    hero = ''
    if icons:
        first = icons[0]
        first_plate = next(m for m, _ in collections if m['id'] == first['plate'])
        hero = f'<span class="hero-face">{icon_font_span(first_plate, first)}</span>'
    template = (ROOT / 'site/icons.template.html').read_text()
    for token, replacement in {'@@ICON_TILES@@': '\n'.join(tiles), '@@ICON_FILTERS@@': filters,
                               '@@SITE_CSS@@': shared_css, '@@SITE_HEADER@@': site_header('icons'), '@@BRAND_FONTS@@': '\n'.join(brand_styles),
                               '@@HERO_ICON@@': hero, '@@ICON_COUNT@@': f'{len(icons):,}',
                               '@@FOUNDRY_COUNT@@': str(len(foundries)), '@@FOUNDRY_CARDS@@': foundry_directory(foundries, plate_labels)}.items():
        template = template.replace(token, replacement)
    yield 'icons.html', template
    yield 'icons.json', json.dumps({'schema_version': 2, 'collections': foundries, 'plates': [m for m, _ in collections],
                                                'types': taxonomy['types'],
                                                'sections': [{k: s[k] for k in ('id', 'label')} for s in sections_used.values()],
                                                'icons': icons}, indent=2, ensure_ascii=False) + '\n'
    readme_path = ROOT / 'README.md'
    if readme_path.is_file():
        readme = readme_path.read_text()
        if README_START in readme:
            yield 'README.md', readme_foundry_index(readme, foundries)


def output_bytes(content):
    return content if isinstance(content, bytes) else content.encode()


def build_catalog():
    # Delay replacing published files until rendering every collection succeeds.
    with tempfile.TemporaryDirectory(dir=ROOT) as directory:
        stage = Path(directory)
        names = set()
        for filename, content in iter_catalog_outputs():
            output = stage / filename
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_bytes(output_bytes(content))
            names.add(filename)
        for filename in sorted(names):
            output = ROOT / filename
            output.parent.mkdir(parents=True, exist_ok=True)
            (stage / filename).replace(output)
    for folder, pattern in (('site/icon-art', '*.js'), ('site/icon-fonts', '*.woff2'), ('icons', '*.html')):
        for old in (ROOT / folder).glob(pattern):
            if old.relative_to(ROOT).as_posix() not in names:
                old.unlink()


SIZE_METRICS = ("y_min", "y_max", "ink_width", "ink_height", "advance_width")


def sizing_profile(path):
    file = path / "source" / "sizing.json"
    if not file.exists():
        return None
    profile = json.loads(file.read_text())
    if not isinstance(profile, dict):
        raise ValueError(f"{file}: sizing.json must contain a rule object.")
    return profile


def sizing_report(font, profile=None, character_style=None):
    """Measure ink, suggest peer outliers, and enforce reviewed family limits.

    Advance widths alone cannot detect a tiny drawing in a normal-sized cell.
    BoundsPen measures curve extrema and resolves components in either outline
    format. Top heights are compared separately from descenders and Q tails.
    """
    glyphs = font.getGlyphSet()
    measurements = {}
    for cp, name in sorted(font.getBestCmap().items()):
        pen = BoundsPen(glyphs)
        glyphs[name].draw(pen)
        x0, y0, x1, y1 = pen.bounds or (0, 0, 0, 0)
        measurements[chr(cp)] = {
            "glyph": name, "codepoint": f"U+{cp:04X}",
            "y_min": y0, "y_max": y1, "ink_width": x1 - x0,
            "ink_height": y1 - y0, "advance_width": font["hmtx"][name][0],
        }
    warnings, violations = [], []
    covered = set()

    def finding(ch, metric, low, high, reason):
        return {"character": ch, "glyph": measurements[ch]["glyph"],
                "metric": metric, "actual": measurements[ch][metric],
                "expected": [low, high], "reason": reason}

    if profile is not None:
        if (not isinstance(profile, dict) or profile.get("schema_version") != 1
                or set(profile) - {"schema_version", "notes", "rules"}
                or not isinstance(profile.get("rules"), list) or not profile["rules"]):
            raise ValueError("sizing.json: expected schema_version 1 and nonempty rules.")
        for rule in profile["rules"]:
            if (not isinstance(rule, dict) or set(rule) - {*SIZE_METRICS, "characters", "notes"}
                    or not isinstance(rule.get("characters"), str) or not rule["characters"]
                    or not isinstance(rule.get("notes"), str) or not rule["notes"].strip()
                    or not any(metric in rule for metric in SIZE_METRICS)):
                raise ValueError("sizing.json: each rule needs characters, metric ranges and notes; unknown keys are invalid.")
            chars = measurements if rule["characters"] == "*" else rule["characters"]
            missing = set(chars) - measurements.keys()
            if missing:
                raise ValueError(f"sizing.json: unsupported characters {sorted(missing)!r}.")
            covered.update(chars)
            for metric in SIZE_METRICS:
                if metric not in rule:
                    continue
                limits = rule[metric]
                if (not isinstance(limits, list) or len(limits) != 2
                        or any(type(v) not in (int, float) or not math.isfinite(v) for v in limits)
                        or limits[0] > limits[1]):
                    raise ValueError(f"sizing.json: {metric} needs a finite [minimum, maximum] range.")
                low, high = limits
                for ch in dict.fromkeys(chars):
                    if not low <= measurements[ch][metric] <= high:
                        violations.append(finding(ch, metric, low, high, rule["notes"]))

    def peer_group(chars, metric, tolerance, label):
        chars = [ch for ch in chars if ch in measurements and measurements[ch][metric] > 0]
        if len(chars) < 3:
            return None
        target = median(measurements[ch][metric] for ch in chars)
        low, high = target * (1 - tolerance), target * (1 + tolerance)
        for ch in chars:
            if not low <= measurements[ch][metric] <= high:
                warnings.append(finding(ch, metric, low, high, f"{label}: peer median {target:.1f}"))
        return target

    peer_group("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "y_max", .20, "capital tops")
    peer_group("0123456789", "y_max", .20, "figure tops")
    capitals_only = character_style == "capitals-only" or all(
        ch in measurements and ch.upper() in measurements
        and measurements[ch]["glyph"] == measurements[ch.upper()]["glyph"]
        for ch in "abcdefghijklmnopqrstuvwxyz")
    if not capitals_only:
        x_height = peer_group("acemnorsuvwxz", "y_max", .20, "lowercase body tops")
        ascender = peer_group("bdfhkl", "y_max", .20, "ascender tops")
        peer_group("ceo", "ink_width", .25, "round lowercase widths")
        if x_height and ascender and ascender > 1.15 * x_height and "t" in measurements:
            low, high = x_height + .20 * (ascender - x_height), 1.15 * ascender
            if not low <= measurements["t"]["y_max"] <= high:
                warnings.append(finding("t", "y_max", low, high, "t should usually rise above the lowercase body"))
    return {"units_per_em": font["head"].unitsPerEm, "measurements": measurements,
            "profile_characters": len(covered), "warnings": warnings, "violations": violations}


def sizing_message(item):
    low, high = item["expected"]
    return (f'{item["character"]!r} ({item["glyph"]}) {item["metric"]}={item["actual"]:.1f}; '
            f'expected {low:.1f}..{high:.1f}: {item["reason"]}')


def sizecheck(slug=None, json_output=False, strict=False):
    reports = {}
    for path in families(slug):
        m = metadata(path)
        with load_source(path, m, encoded_only=m.get('font_export_glyphs') == 'encoded') as font:
            reports[path.name] = sizing_report(font, sizing_profile(path), m.get("character_style"))
    if json_output:
        print(json.dumps(reports, indent=2, ensure_ascii=False))
    else:
        for name, report in reports.items():
            print(f'{name}: measured {len(report["measurements"])} characters in font units; '
                  f'{report["profile_characters"]} covered by reviewed rules; '
                  f'{len(report["violations"])} violations, {len(report["warnings"])} review warnings')
            for label, key in (("ERROR", "violations"), ("REVIEW", "warnings")):
                for item in report[key]:
                    print(f"  {label}: {sizing_message(item)}")
    if any(r["violations"] or (strict and r["warnings"]) for r in reports.values()):
        raise ValueError("Character sizing check failed. Review the reported glyphs against the historical source.")


def validate_family(path):
    m = metadata(path)
    profile = sizing_profile(path)
    expected = None
    expected_icon_bounds = {}
    check_origins = m.get("kind") != "icons" and m.get("preserve_truetype_origins", False)
    expected_text_bounds = {}
    approximations, decompositions = {}, {}
    if any((path / 'source/truetype-glyphs').glob('*.json')) or (path / 'source/font-parts.json').exists():
        with load_source(path, m, encoded_only=m.get('font_export_glyphs') == 'encoded') as master:
            approximations = truetype_approximations(path, master)
            from font_parts import load_parts
            decompositions = load_parts(path, master)
    for folder, ext in [("fonts", "otf"), ("fonts", "ttf"), ("web", "woff"), ("web", "woff2")]:
        file = path / folder / f'{m["postscript_name"]}.{ext}'
        with TTFont(file, checkChecksums=2) as font:
            if m.get("preserve_engraved_rules"):
                if ext == "otf":
                    engraved_cff = font.reader["CFF "]
                elif ext == "ttf" and (
                        "glyf" not in font or "prep" not in font or "gasp" not in font or
                        font["maxp"].maxStackElements < 2 or font["gasp"].gaspRange != {0xFFFF: 0x0A} or
                        font["prep"].program.getBytecode() != engraving_program().getBytecode()):
                    raise ValueError(f"{file}: missing engraved rule rendering settings.")
                elif folder == "web" and ("CFF " not in font or font.reader["CFF "] != engraved_cff):
                    raise ValueError(f"{file}: engraved web outlines differ from OTF.")
            if decompositions:
                from font_parts import validate_parts
                validate_parts(font, decompositions)
            cmap = font.getBestCmap()
            if m.get("kind") == "icons":
                expected_cmap = {32: "space"} | {int(i["codepoint"], 16): i["glyph"] for i in m["icons"]}
                if cmap != expected_cmap:
                    raise ValueError(f"{file}: icon coverage differs from the stable manifest.")
                if font["hhea"].ascent - font["hhea"].descent != font["head"].unitsPerEm or font["hhea"].lineGap:
                    raise ValueError(f"{file}: icons need a one-em box with no line gap.")
                bounds_set = font.getGlyphSet()
                drawings = [entry for icon in m["icons"] for entry in
                            ([icon] if m.get('font_export_glyphs') == 'encoded' else [icon, *icon.get("multitone_layers", [])])]
                for icon in drawings:
                    if icon["glyph"] not in bounds_set:
                        raise ValueError(f"{file}: missing multitone layer.")
                    # CFF can retain isolated move/close contours from tracing.
                    # They have no ink and TrueType correctly drops them.
                    pen = BoundsPen(bounds_set, ignoreSinglePoints=True)
                    bounds_set[icon["glyph"]].draw(pen)
                    if pen.bounds is None:
                        raise ValueError(f"{file}: empty visible character or tonal layer {icon['glyph']}.")
                    if pen.bounds:
                        x0, y0, x1, y1 = pen.bounds
                        if (x0 < 0 or x1 > font["hmtx"][icon["glyph"]][0]
                                or y0 < font["hhea"].descent or y1 > font["hhea"].ascent):
                            raise ValueError(f"{file}: icon would clip its SVG/em box.")
                        if ext == "otf":
                            expected_icon_bounds[icon["glyph"]] = pen.bounds
                        elif any(abs(a - b) > max(2, approximations.get(icon['glyph'], {}).get('max_bound_delta', 0)) for a, b in zip(
                                pen.bounds, expected_icon_bounds[icon["glyph"]])):
                            raise ValueError(f"{file}: icon layer changed position during conversion: {icon['glyph']}.")
            else:
                try:
                    validate_text_coverage(m, cmap)
                except ValueError as exc:
                    raise ValueError(f"{file}: {exc}") from exc
            if font["OS/2"].fsType != 0:
                raise ValueError(f"{file}: embedding must be unrestricted.")
            if font["head"].yMax > font["OS/2"].usWinAscent or -font["head"].yMin > font["OS/2"].usWinDescent:
                raise ValueError(f"{file}: Windows line metrics would clip glyphs.")
            expected_notice = COPYRIGHT_NOTICE + ". Historical design: " + m["designer"] + "."
            if font['name'].getDebugName(0) != expected_notice or font['name'].getDebugName(8) != COPYRIGHT_HOLDER:
                raise ValueError(f"{file}: copyright holder metadata mismatch.")
            if "CFF " in font:
                top = font["CFF "].cff.topDictIndex[0]
                if oversized_cff_program(font):
                    raise ValueError(f'{file}: CFF drawing program exceeds 65,535 bytes.')
                if top.Notice != expected_notice or top.Copyright != COPYRIGHT_NOTICE:
                    raise ValueError(f"{file}: CFF copyright metadata mismatch.")
            if (font['name'].getDebugName(13) != font_license_text()
                    or font['name'].getDebugName(14) != FONT_LICENSE_URL):
                raise ValueError(f"{file}: missing {FONT_LICENSE} metadata. Run build.")
            if font['name'].getDebugName(1) != m['name'] or font['name'].getDebugName(5) != 'Version ' + m['version']:
                raise ValueError(f"{file}: family/version metadata mismatch.")
            # Registered outlines have format-specific control-point LSBs.
            # Compare advances here and actual ink positions separately.
            metrics = ({name: width for name, (width, _) in font["hmtx"].metrics.items()}
                       if m.get("kind") == "icons" or check_origins else font["hmtx"].metrics)
            shape = (cmap, font.getGlyphOrder(), metrics)
            if expected is not None and shape != expected:
                raise ValueError(f"{file}: formats have inconsistent characters or spacing.")
            expected = shape
            glyph_set = font.getGlyphSet()
            if check_origins:
                # Include unencoded contextual alternates and ligatures.
                for name in font.getGlyphOrder():
                    if "glyf" in font:
                        glyph = font["glyf"][name]
                        if glyph.numberOfContours and glyph.xMin != font["hmtx"][name][1]:
                            raise ValueError(f"{file}: shifted TrueType origin for {name}.")
                    ink = BoundsPen(glyph_set, ignoreSinglePoints=True)
                    glyph_set[name].draw(ink)
                    if ext == "otf":
                        expected_text_bounds[name] = ink.bounds
                    else:
                        original = expected_text_bounds[name]
                        if (bool(original) != bool(ink.bounds) or
                                (original and any(abs(a - b) > 2 for a, b in zip(original, ink.bounds)))):
                            raise ValueError(f"{file}: text glyph changed position during conversion: {name}.")
            for cp, glyph in cmap.items():
                if 'glyf' in font:
                    drawing = font['glyf'][glyph]
                    coordinates, contours, _ = drawing.getCoordinates(font['glyf'])
                    if len(coordinates) > MAX_TRUETYPE_POINTS:
                        raise ValueError(f'{file}: {glyph} exceeds the compatible TrueType point limit.')
                    if len(contours) >= 4095:
                        raise ValueError(f'{file}: {glyph} exceeds the font renderer contour limit.')
                else:
                    counter = CFFPointPen()
                    glyph_set[glyph].draw(counter)
                    if counter.points > MAX_RENDERER_POINTS:
                        raise ValueError(f'{file}: {glyph} exceeds the compatible CFF point limit.')
                bounds = BoundsPen(glyph_set, ignoreSinglePoints=True); glyph_set[glyph].draw(bounds)
                if bounds.bounds is None and not chr(cp).isspace() and cp not in (0, 13, 0x200b, 0x200c, 0x200d, 0xfeff):
                    raise ValueError(f"{file}: empty visible character U+{cp:04X}.")
            for ch in m["sample_text"]:
                if ord(ch) not in cmap:
                    raise ValueError(f"{file}: sample text uses unsupported character {ch!r}.")
            sizes = sizing_report(font, profile, m.get("character_style"))
            if sizes["violations"]:
                raise ValueError(f"{file}: character sizing violations:\n" +
                                 "\n".join(sizing_message(item) for item in sizes["violations"]))
            if ext == "otf":
                for item in sizes["warnings"]:
                    print(f"Review sizing {path.name}: {sizing_message(item)}")
    for name in LICENSE_FILES:
        if not (path / name).is_file() or (path / name).read_bytes() != (ROOT / name).read_bytes():
            raise ValueError(f"{path.name}: missing or stale {name}. Run build.")
    if FONT_LICENSE not in (path / 'README.md').read_text():
        raise ValueError(f"{path.name}: README must explain {FONT_LICENSE}. Run build.")
    if m.get('kind') == 'icons':
        for archive in (path / 'downloads').glob(f'{m["id"]}-web*.zip'):
            with zipfile.ZipFile(archive) as bundle:
                for name in LICENSE_FILES:
                    member = f'collection/{m["id"]}/{name}'
                    if member not in bundle.namelist() or bundle.read(member) != (ROOT / name).read_bytes():
                        raise ValueError(f"{archive}: missing or stale {name}. Run build.")
                if 'README.md' not in bundle.namelist() or FONT_LICENSE.encode() not in bundle.read('README.md'):
                    raise ValueError(f"{archive}: README must explain {FONT_LICENSE}. Run build.")
    if (path / "SHA256SUMS.txt").read_text() != checksums(path):
        raise ValueError(f"{path.name}: stale checksums. Run build.")
    print(f"Validated {path.name}: formats, coverage, outlines, sizing, licensing and checksums")


def check(slug=None, reuse_artwork=False, *, check_catalog=True):
    selected = families(slug)
    for path in selected:
        validate_family(path)
    # Rebuild from committed source in isolation. Comparing all outputs detects
    # manual binary edits, stale proofs, and source changes not rebuilt for review.
    with tempfile.TemporaryDirectory(prefix="font-revival-check-") as temp:
        for path in selected:
            clone = Path(temp) / path.name
            shutil.copytree(path, clone, ignore=shutil.ignore_patterns('__pycache__', '*.pyc', '*.pyo'))
            # A collection-wide check includes typefaces as well as icons.
            # Artwork reuse is an icon-only optimisation; typefaces still get
            # their ordinary complete rebuild when this flag is requested.
            m = metadata(path)
            reuse = (reuse_artwork and m.get('kind') == 'icons'
                     and (slug is not None or m.get('font_export_glyphs') == 'encoded'))
            build_family(clone, reuse_artwork=reuse)
            original = {p.relative_to(path): digest(p) for p in family_files(path)}
            rebuilt = {p.relative_to(clone): digest(p) for p in family_files(clone)}
            differences = sorted(str(p) for p in original.keys() | rebuilt.keys() if original.get(p) != rebuilt.get(p))
            if differences:
                raise ValueError(f'{path.name}: rebuild differs: {", ".join(differences)}. Run build with requirements.txt.')
            shutil.rmtree(clone)
    # Check all cards even when checking one family. Rendering in memory avoids
    # copying large historical scans and temporarily mutating the global ROOT.
    if check_catalog:
        for file, content in iter_catalog_outputs():
            if (ROOT / file).read_bytes() != output_bytes(content):
                raise ValueError(f"{file} is stale. Run build.")
    print("Rebuild matches every selected output." +
          (" Unchanged icon artwork was verified by checksum and reused." if reuse_artwork else ""))


def new_family(args):
    path = family_dir(args.id)
    if path.exists():
        raise ValueError(f"{args.id} already exists; edit it using the improvement workflow.")
    path.mkdir(parents=True)
    for sub in ("reference", "source/glyphs", "specimens"):
        (path / sub).mkdir(parents=True)
    write_json(path / "font.json", {
        "schema_version": 1, "id": args.id, "name": args.name, "style": "Regular", "version": "1.000",
        "postscript_name": re.sub(r"[^A-Za-z0-9]", "", args.name) + "-Regular",
        "year": args.year, "designer": "TODO: historical designer or documented attribution",
        "foundry": "TODO: historical foundry", "description": "TODO: one sentence describing this revival",
        "license": FONT_LICENSE, "copyright": COPYRIGHT_NOTICE, "sample_text": "The quick brown fox jumps over the lazy dog",
        "observed": "TODO: characters directly evidenced by the historical sources",
        "reconstructed": "TODO: inferred or newly drawn characters; use None if all are observed",
        "sources": [{"title": "TODO", "url": "TODO", "rights": "TODO", "rights_url": "TODO", "file": "reference/TODO.png"}],
        "revival": {"author": COPYRIGHT_HOLDER, "tools": [], "notes": ""},
    })
    (path / "CHANGELOG.md").write_text(f"# Changes\n\n## 1.000\n\n- Initial revival.\n")
    print(f"Created {path.relative_to(ROOT)}. Complete font.json, add references, then import an OTF master.")


def import_font(args):
    path = family_dir(args.id)
    m = metadata(path)
    output = path / "source" / "font.ttx"
    if output.exists() and not args.replace:
        raise ValueError("Source exists. Use --replace intentionally, or edit individual glyphs.")
    with TTFont(args.font, recalcTimestamp=False) as font:
        if "CFF " not in font or "fvar" in font:
            raise ValueError("Export a static OpenType/CFF (.otf) master from your font editor or generator.")
        normalize(font, m)
        output.parent.mkdir(parents=True, exist_ok=True)
        if getattr(args, 'binary_charstrings', False):
            # TTX supports raw CFF charstrings. Keep large masters practical to
            # parse while their full editable SVG glyph overrides stay textual.
            compiled = io.BytesIO()
            font.save(compiled)
            compiled.seek(0)
            with TTFont(compiled, recalcTimestamp=False) as binary:
                # CFF's ordinary XML dumper eagerly disassembles every glyph.
                # Its standard raw CharString representation round-trips the
                # same bytes and avoids millions of text instruction tokens.
                binary['CFF '].cff.topDictIndex[0].decompileAllCharStrings = lambda: None
                binary.saveXML(output)
        else:
            font.saveXML(output)
    print(f"Imported {output.relative_to(ROOT)}. Run build {args.id}.")


def export_glyph(args):
    path = family_dir(args.id)
    m = metadata(path)
    font = load_source(path, m)
    name = font.getBestCmap().get(ord(args.character)) if len(args.character) == 1 else args.character
    if name not in font.getGlyphOrder():
        raise ValueError(f"Unknown glyph {args.character!r}.")
    output = path / "source" / "glyphs" / f"{name}.json"
    if output.exists():
        raise ValueError(f"{output.relative_to(ROOT)} already exists; edit that file.")
    pen = SVGPathPen(font.getGlyphSet())
    font.getGlyphSet()[name].draw(pen)
    write_json(output, {"glyph": name, "advance_width": font["hmtx"].metrics[name][0],
                        "path": pen.getCommands(), "notes": "Font units; y increases upwards. Record your design rationale here."})
    print(f"Edit {output.relative_to(ROOT)}, then build {args.id}.")


def comparison(args):
    path = family_dir(args.id)
    m = metadata(path)
    after = path / "fonts" / f'{m["postscript_name"]}.ttf'
    samples = (("Before", Path(args.before), getattr(args, "before_text", None) or args.text),
               ("After", after, args.text))
    above = below = 0
    for _, file, sample in samples:
        with TTFont(file) as font:
            if any(ord(ch) not in font.getBestCmap() for ch in sample):
                raise ValueError(f"Comparison text contains characters absent from {file}.")
            ascent, descent = proof_extents(font)
            above, below = max(above, ascent), max(below, descent)
    # Share one vertical scale across the two revisions. Keep all three
    # sizes in proportion, with six points clear between successive lines.
    rows = [(84, 112), (36, 183), (20, 226)]
    scale = min(1, 100 / max(1, rows[0][0] * above), 34 / max(1, rows[-1][0] * below))
    for (size, offset), (next_size, next_offset) in zip(rows, rows[1:]):
        scale = min(scale, (next_offset - offset - 6) / max(1, size * below + next_size * above))
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    c = canvas.Canvas(str(output), pagesize=(842, 595), invariant=1)
    c.setTitle(m["name"] + " | Revision comparison")
    c.setAuthor(COPYRIGHT_HOLDER)
    for index, (label, file, sample) in enumerate(samples):
        name = f"comparison-{index}-{digest(Path(file))[:12]}"
        register_pdf_font(name, file)
        top = 550 - index * 280
        c.setFont("Helvetica", 11); c.drawString(40, top, m["name"] + " / " + label)
        for size, offset in rows:
            fit_pdf(c, sample, name, size * scale, 40, top - offset, 762,
                    shape=proof_profile(path).get("shape_pdf_samples") is True)
    c.save()
    print(f"Wrote {output}")


def package(slug=None, *, check_catalog=True):
    check(slug, check_catalog=check_catalog)
    out = ROOT / "dist"
    out.mkdir(exist_ok=True)
    for path in families(slug):
        m = metadata(path)
        archive = out / f'{m["id"]}-{m["version"]}.zip'
        with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            for file in family_files(path):
                info = zipfile.ZipInfo(f'{path.name}/{file.relative_to(path).as_posix()}', (2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                z.writestr(info, file.read_bytes())
        print(f"Packaged {archive.relative_to(ROOT)}")
    (out / "SHA256SUMS.txt").write_text("".join(f"{digest(p)}  {p.name}\n" for p in sorted(out.glob("*.zip"))))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("build", "check", "package"):
        sub = commands.add_parser(command)
        sub.add_argument("id", nargs="?")
        if command != 'package':
            sub.add_argument('--reuse-artwork', action='store_true',
                             help='For font-only icon revisions: verify and reuse unchanged SVG/PNG artwork')
    sub = commands.add_parser("sizecheck", help="Audit source glyph sizes and enforce reviewed family limits")
    sub.add_argument("id", nargs="?")
    sub.add_argument("--json", action="store_true", help="Print all measurements and findings as JSON")
    sub.add_argument("--strict", action="store_true", help="Also fail on heuristic review warnings")
    sub = commands.add_parser("new", help="Scaffold a family")
    sub.add_argument("id"); sub.add_argument("--name", required=True); sub.add_argument("--year", type=int, required=True)
    sub = commands.add_parser("import", help="Import an OTF into the shared editable source format")
    sub.add_argument("id"); sub.add_argument("font", type=Path); sub.add_argument("--replace", action="store_true")
    sub.add_argument("--binary-charstrings", action="store_true", help="Use standard raw CFF charstrings in TTX for exceptionally large masters")
    sub = commands.add_parser("glyph", help="Export an existing glyph as an editable SVG path in JSON")
    sub.add_argument("id"); sub.add_argument("character")
    sub = commands.add_parser("compare", help="Make a before/after PDF for a font revision")
    sub.add_argument("id"); sub.add_argument("--before", required=True); sub.add_argument("--text", required=True)
    sub.add_argument("--before-text", help="Use a separate sample for an earlier revision missing a new character")
    sub.add_argument("--output", default="workspace/comparison.pdf")
    args = parser.parse_args()
    try:
        if args.command == "build":
            for path in families(args.id):
                build_family(path, reuse_artwork=args.reuse_artwork)
            build_catalog()
        elif args.command == "check": check(args.id, reuse_artwork=args.reuse_artwork)
        elif args.command == "sizecheck": sizecheck(args.id, args.json, args.strict)
        elif args.command == "package": package(args.id)
        elif args.command == "new": new_family(args)
        elif args.command == "import": import_font(args)
        elif args.command == "glyph": export_glyph(args)
        elif args.command == "compare": comparison(args)
    except (ValueError, KeyError, OSError) as exc:
        parser.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
