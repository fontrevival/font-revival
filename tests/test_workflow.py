"""Exercise maintenance operations and catch release regressions."""

import contextlib
import importlib.util
import io
import json
import shutil
import sys
import tempfile
import unittest
import zipfile
from unittest.mock import patch
from argparse import Namespace
from html.parser import HTMLParser
from pathlib import Path

from fontTools.pens.recordingPen import RecordingPen
from fontTools.ttLib import TTFont
from PIL import Image

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
spec = importlib.util.spec_from_file_location("fontrevival", REPO / "scripts/fontrevival.py")
revival = importlib.util.module_from_spec(spec)
spec.loader.exec_module(revival)


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        for notice in revival.LICENSE_FILES:
            shutil.copyfile(REPO / notice, self.root / notice)
        shutil.copytree(REPO / "site", self.root / "site")
        self.family = self.root / "collection" / "johnson-1892"
        shutil.copytree(REPO / "collection" / "johnson-1892", self.family)
        revival.ROOT = self.root
        self.output = contextlib.redirect_stdout(io.StringIO())
        self.output.__enter__()

    def tearDown(self):
        self.output.__exit__(None, None, None)
        revival.ROOT = REPO
        self.temp.cleanup()

    def test_unpointed_hebrew_pdf_uses_visual_order(self):
        words = "כתב עברי."
        self.assertEqual(revival.specimen_pdf_text(words, {"specimen_direction": "rtl"}),
                         ".ירבע בתכ")
        self.assertEqual(revival.specimen_pdf_text(words, {}), words)
        for mixed in ("עברית 12", "עברית (כתב)", "שָׁלוֹם"):
            with self.subTest(text=mixed), self.assertRaises(ValueError):
                revival.specimen_pdf_text(mixed, {"specimen_direction": "rtl"})

    def test_ids_cannot_escape_collection(self):
        for value in ("../outside", "/tmp/font", "font/name", "Mixed Case"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                revival.family_dir(value)

    def test_pdf_shaper_does_not_repack_font_layout_tables(self):
        meta = revival.metadata(self.family)
        with TTFont(self.family / "fonts/Johnson1892-Regular.otf") as original:
            layout = original.reader["GPOS"]
        with revival.load_source(self.family, meta) as master:
            self.assertEqual(master["GPOS"].compile(master), layout)
            quadratic = revival.to_truetype(master)
            self.assertEqual(quadratic["GPOS"].compile(quadratic), layout)
        # Use the A–Z range so that kerning survives the gallery subset.
        records = [{'codepoint': f'{code:04X}'} for code in range(65, 91)]
        files = revival.icon_browse_fonts([(meta, records)])
        with TTFont(io.BytesIO(files['site/icon-fonts/johnson-1892-000.woff2'])) as subset:
            subset.cfg[revival.USE_HARFBUZZ_REPACKER] = False
            self.assertEqual(subset.reader['GPOS'], subset['GPOS'].compile(subset))

    def test_preserve_truetype_origins_aligns_control_boxes_and_keeps_widths(self):
        meta = revival.metadata(self.family)
        path = self.family / "fonts/Johnson1892-Regular.ttf"
        with TTFont(path) as old:
            widths = {name: m[0] for name, m in old["hmtx"].metrics.items()}
            # Curved stems can have an off-curve point to the left of the ink.
            self.assertNotEqual(old["glyf"]["parenleft"].xMin, old["hmtx"]["parenleft"][1])
        revival.write_json(self.family / "font.json", dict(meta, preserve_truetype_origins=True))
        revival.build_family(self.family)
        revival.validate_family(self.family)
        for folder, ext in (("fonts", "ttf"), ("web", "woff"), ("web", "woff2")):
            with self.subTest(ext=ext), TTFont(self.family / folder / f"{path.stem}.{ext}") as font:
                for name, width in widths.items():
                    advance, bearing = font["hmtx"][name]
                    self.assertEqual(advance, width)
                    if font["glyf"][name].numberOfContours:
                        self.assertEqual(bearing, font["glyf"][name].xMin)
        with TTFont(io.BytesIO(path.read_bytes())) as font:
            width, bearing = font["hmtx"]["parenleft"]
            font["hmtx"]["parenleft"] = width, bearing + 4
            font.save(path)
        with self.assertRaisesRegex(ValueError, "shifted TrueType origin"):
            revival.validate_family(self.family)

    def test_engraved_rules_keep_closed_edges_and_skip_curves(self):
        # Include a closing horizontal edge and a clipped end with a control point.
        pen = revival.TTGlyphPen({})
        pen.moveTo((40, 101))
        pen.lineTo((40, 104))
        pen.lineTo((0, 104))
        pen.lineTo((0, 101))
        pen.closePath()
        pen.moveTo((0, 150))
        pen.qCurveTo((30, 150), (41, 152))
        pen.lineTo((0, 150))
        pen.closePath()
        pen.moveTo((0, 300))
        pen.lineTo((50, 300))
        pen.lineTo((0, 360))
        pen.closePath()
        glyph = pen.glyph()
        original = list(glyph.coordinates)
        flags = list(glyph.flags)
        revival.subdivide_engraved_rules(glyph, 1000)
        self.assertEqual(list(glyph.coordinates[:10]), [
            (40, 101), (40, 104), (30, 104), (20, 104), (10, 104), (0, 104),
            (0, 101), (10, 101), (20, 101), (30, 101)])
        self.assertEqual(list(glyph.coordinates[10:]), original[4:])
        self.assertEqual(list(glyph.flags[10:]), flags[4:])
        self.assertEqual(glyph.endPtsOfContours, [9, 12, 15])
        revival.subdivide_engraved_rules(glyph, 1000)
        self.assertEqual(glyph.endPtsOfContours, [9, 12, 15])

    def test_engraved_rules_use_native_controls_and_matching_web_outlines(self):
        meta = revival.metadata(self.family)
        with revival.load_source(self.family, meta) as source:
            default = revival.to_truetype(source)
            self.assertNotIn("prep", default)
            self.assertNotIn("gasp", default)
        revival.write_json(self.family / "font.json", dict(meta, preserve_engraved_rules="yes"))
        with self.assertRaisesRegex(ValueError, "preserve_engraved_rules"):
            revival.metadata(self.family)
        revival.write_json(self.family / "font.json", dict(meta, preserve_engraved_rules=True))
        revival.build_family(self.family)
        revival.validate_family(self.family)
        name = meta["postscript_name"]
        with TTFont(self.family / "fonts" / f"{name}.otf") as font:
            outlines = font.reader["CFF "]
        for ext in ("woff", "woff2"):
            with self.subTest(ext=ext), TTFont(self.family / "web" / f"{name}.{ext}") as font:
                self.assertEqual(font.reader["CFF "], outlines)
                self.assertEqual(font["hmtx"].metrics, default["hmtx"].metrics)
        path = self.family / "fonts" / f"{name}.ttf"
        with TTFont(io.BytesIO(path.read_bytes())) as font:
            self.assertEqual(font["gasp"].gaspRange, {65535: 10})
            self.assertEqual(font["prep"].program.getBytecode(), bytes.fromhex("B8 01 FF 85 B1 01 01 8E"))
            self.assertEqual(font["hmtx"].metrics, default["hmtx"].metrics)
            font.flavor = "woff"
            font.save(self.family / "web" / f"{name}.woff")
            with self.assertRaisesRegex(ValueError, "engraved web outlines"):
                revival.validate_family(self.family)
            font.flavor = None
            del font["prep"]
            font.save(path)
        with self.assertRaisesRegex(ValueError, "missing engraved rule"):
            revival.validate_family(self.family)

    def test_source_review_leaves_room_for_deep_descenders(self):
        revival.write_json(self.family / "source/proof.json", {"deep_descenders": True})
        revival.write_json(self.family / "source/tracing.json", {
            "glyphs": {}, "review_characters": "", "review_words": ["Q", "Q", "Q", "Q"]
        })
        revival.write_json(self.family / "source/companions.json", {"glyphs": {}})
        with patch.object(revival, "fit_pdf") as fit:
            revival.source_review(self.family, revival.metadata(self.family))
        baselines = [call.args[5] for call in fit.call_args_list]
        self.assertEqual(len(baselines), 4)
        for upper, lower, size in zip(baselines, baselines[1:], (64, 36, 24)):
            self.assertGreater(upper - size * 0.45, lower + 65 + 9)

    def test_illustrated_capitals_clear_proof_labels_and_other_samples(self):
        revival.write_json(self.family / "source/proof.json", {"deep_descenders": True})
        revival.write_json(self.family / "source/tracing.json", {
            "glyphs": {}, "review_characters": "A", "review_words": []
        })
        revival.write_json(self.family / "source/companions.json", {"glyphs": {}})
        m = revival.metadata(self.family)
        with patch.object(revival, "proof_extents", return_value=(0.975, 0.683)), \
                patch.object(revival.canvas.Canvas, "setFont") as font:
            revival.source_review(self.family, m)
        size, = [call.args[1] for call in font.call_args_list if call.args[0].endswith("-source-review")]
        self.assertLessEqual(size * 0.683, 29.001)
        self.assertGreater(size, 40)

        before = self.family / "fonts/Johnson1892-Regular.ttf"
        args = Namespace(id="johnson-1892", before=before, text="A", output=self.root / "proof.pdf")
        with patch.object(revival, "proof_extents", side_effect=[(0.975, 0.1), (0.7, 0.683)] * 2), \
                patch.object(revival, "fit_pdf") as draw:
            revival.comparison(args)
        lines = [(call.args[3], call.args[5]) for call in draw.call_args_list]
        self.assertEqual(len(lines), 6)
        self.assertEqual([s for s, _ in lines[:3]], [s for s, _ in lines[3:]])
        for (s, y), (t, z) in zip(lines, lines[1:]):
            self.assertGreaterEqual(y - 0.683 * s - z - 0.975 * t, 5.999)

    def test_pdf_word_samples_fit_the_positioned_line(self):
        font = self.family / "fonts/Johnson1892-Regular.ttf"
        name = "johnson-kerning-test"
        revival.register_pdf_font(name, font)
        width = revival.pdfmetrics.stringWidth("AV", name, 100)
        c = revival.canvas.Canvas(io.BytesIO(), invariant=1)
        with patch.object(c, "setFont", wraps=c.setFont) as set_font:
            revival.fit_pdf(c, "AV", name, 100, 0, 50, 90, shape=True)
            # Johnson's AV pair removes 55 units per em.
            self.assertAlmostEqual(set_font.call_args.args[1], 100 * 90 / (width - 5.5))
            self.assertIn("(A) 55 (V)", c.getCurrentPageContent())
            revival.fit_pdf(c, "AV", name, 100, 0, 80, 90)
            self.assertAlmostEqual(set_font.call_args.args[1], 100 * 90 / width)
            self.assertIn("(AV) Tj", c.getCurrentPageContent())

    def test_scaffold_refuses_to_overwrite_existing_work(self):
        before = (self.family / "font.json").read_bytes()
        with self.assertRaisesRegex(ValueError, "already exists"):
            revival.new_family(Namespace(id="johnson-1892", name="Replacement", year=1892))
        self.assertEqual(before, (self.family / "font.json").read_bytes())

    def test_new_family_requires_provenance_then_can_import_and_build(self):
        revival.new_family(Namespace(id="example-1890", name="Example 1890", year=1890))
        path = self.root / "collection/example-1890"
        self.assertEqual(json.loads((path / 'font.json').read_text())['license'], 'MIT OR OFL-1.1')
        with self.assertRaisesRegex(ValueError, "fill in"):
            revival.metadata(path)
        m = json.loads((self.family / "font.json").read_text())
        m.update(id="example-1890", name="Example 1890", postscript_name="Example1890-Regular", year=1890)
        shutil.copytree(self.family / "reference", path / "reference", dirs_exist_ok=True)
        revival.write_json(path / "font.json", m)
        revival.import_font(Namespace(id=m["id"], font=self.family / "fonts/Johnson1892-Regular.otf", replace=False))
        revival.build_family(path)
        revival.validate_family(path)
        with self.assertRaisesRegex(ValueError, "Source exists"):
            revival.import_font(Namespace(id=m["id"], font=path / "fonts/Example1890-Regular.otf", replace=False))

    def test_license_choice_reaches_every_font_format_source_and_release(self):
        with TTFont(self.family / 'fonts/Johnson1892-Regular.otf') as original:
            original_tables = {tag: original[tag].compile(original) for tag in
                               ('CFF ', 'cmap', 'hmtx', 'GPOS', 'GSUB') if tag in original}
        revival.build_family(self.family)
        for folder, ext in (('fonts', 'otf'), ('fonts', 'ttf'), ('web', 'woff'), ('web', 'woff2')):
            with self.subTest(format=ext), TTFont(self.family / folder / f'Johnson1892-Regular.{ext}') as font:
                notice = font['name'].getDebugName(13)
                self.assertIn('SPDX-License-Identifier: MIT OR OFL-1.1', notice)
                for name in ('LICENSE', 'OFL.txt', 'FONT-LICENSES.txt'):
                    self.assertIn((REPO / name).read_text().strip(), notice)
                self.assertEqual(font['name'].getDebugName(14), 'https://font-revival.com/FONT-LICENSES.txt')
                self.assertEqual(font['OS/2'].fsType, 0)
                if ext == 'otf':
                    self.assertEqual(original_tables, {tag: font[tag].compile(font) for tag in original_tables})
        # Check the stored master independently of normalize(), which repairs metadata.
        with TTFont() as source:
            source.importXML(self.family / 'source/font.ttx')
            self.assertEqual(source['name'].getDebugName(13), notice)
            self.assertEqual(source['name'].getDebugName(14), revival.FONT_LICENSE_URL)
        cache = self.family / 'source/__pycache__/prepare.cpython-312.pyc'
        cache.parent.mkdir(exist_ok=True)
        cache.write_bytes(b'local interpreter cache')
        revival.package(['johnson-1892'], check_catalog=False)
        archive = next((self.root / 'dist').glob('johnson-1892-*.zip'))
        with zipfile.ZipFile(archive) as bundle:
            self.assertNotIn('johnson-1892/source/__pycache__/prepare.cpython-312.pyc', bundle.namelist())
            self.assertIn('johnson-1892/source/font.ttx', bundle.namelist())
            for name in ('LICENSE', 'OFL.txt', 'FONT-LICENSES.txt'):
                self.assertEqual(bundle.read(f'johnson-1892/{name}'), (REPO / name).read_bytes())
            self.assertIn(b'MIT OR OFL-1.1', bundle.read('johnson-1892/README.md'))

    def test_validation_rejects_stale_license_metadata_and_missing_notices(self):
        revival.build_family(self.family)
        path = self.family / 'fonts/Johnson1892-Regular.otf'
        original = path.read_bytes()
        for name_id, old_value in ((13, (REPO / 'LICENSE').read_text().strip()),
                                   (14, 'https://opensource.org/license/mit')):
            with self.subTest(name_id=name_id):
                with TTFont(io.BytesIO(original), recalcTimestamp=False) as font:
                    font['name'].setName(old_value, name_id, 3, 1, 0x409)
                    font.save(path)
                with self.assertRaisesRegex(ValueError, 'missing MIT OR OFL-1.1 metadata'):
                    revival.validate_family(self.family)
        path.write_bytes(original)
        for name in ('LICENSE', 'OFL.txt', 'FONT-LICENSES.txt'):
            with self.subTest(missing=name):
                (self.family / name).unlink()
                with self.assertRaisesRegex(ValueError, 'missing or stale'):
                    revival.validate_family(self.family)
                shutil.copyfile(REPO / name, self.family / name)
        (self.family / 'README.md').write_text('MIT only')
        with self.assertRaisesRegex(ValueError, 'README must explain'):
            revival.validate_family(self.family)

    def test_clean_rebuild_is_identical(self):
        revival.build_family(self.family)
        revival.build_catalog()
        revival.check()

    def test_selected_check_ignores_unrelated_families_but_detects_stale_outputs(self):
        revival.build_family(self.family)
        unrelated = self.root / 'collection/unrelated-1890'
        unrelated.mkdir()
        (unrelated / 'font.json').write_text('invalid metadata')
        with patch.object(revival, 'catalog_outputs', side_effect=AssertionError('Unchanged gallery')):
            revival.check(['johnson-1892'], check_catalog=False)
            (self.family / 'specimens/specimen.pdf').write_bytes(b'stale proof')
            (self.family / 'SHA256SUMS.txt').write_text(revival.checksums(self.family))
            with self.assertRaisesRegex(ValueError, 'rebuild differs'):
                revival.check(['johnson-1892'], check_catalog=False)

    def test_limited_revival_enforces_exact_declared_coverage_in_all_formats(self):
        from fontTools import subset
        m = revival.metadata(self.family)
        m.update(character_set=' ABCabc', character_set_notes='Only the surviving letters.',
                 sample_text='ABC abc')
        revival.write_json(self.family / 'font.json', m)
        with TTFont(self.family / 'fonts/Johnson1892-Regular.otf') as font:
            selection = subset.Subsetter()
            selection.populate(unicodes=[ord(ch) for ch in m['character_set']])
            selection.subset(font)
            font.saveXML(self.family / 'source/font.ttx')
        sizing = self.family / 'source/sizing.json'
        if sizing.exists():
            sizing.unlink()
        shutil.rmtree(self.family / 'source/glyphs', ignore_errors=True)
        # The release font already contains the old edits. Their original
        # tracing recipe belongs to the full alphabet, not this subset fixture.
        tracing = self.family / 'source/tracing.json'
        if tracing.exists():
            tracing.unlink()
        revival.build_family(self.family)
        revival.validate_family(self.family)
        for characters in (' ABCabcD', ' ABab'):
            m['character_set'] = characters
            revival.write_json(self.family / 'font.json', m)
            with self.assertRaisesRegex(ValueError, 'coverage differs'):
                revival.validate_family(self.family)

    def test_limited_coverage_requires_a_valid_explicit_inventory_and_reason(self):
        original = revival.metadata(self.family)
        for characters in ('', 'AA ', 'ABC', ' A\n', ' A\ud800', [' ', 'A']):
            with self.subTest(characters=repr(characters)):
                (self.family / 'font.json').write_text(json.dumps(original | {
                    'character_set': characters, 'character_set_notes': 'Surviving forms.'}))
                with self.assertRaisesRegex(ValueError, 'character_set'):
                    revival.metadata(self.family)
        revival.write_json(self.family / 'font.json', original | {'character_set': ' ABC'})
        with self.assertRaisesRegex(ValueError, 'character_set_notes'):
            revival.metadata(self.family)

    def test_gallery_titles_require_coverage_for_the_whole_name(self):
        def title(name, chars, **profile):
            m = dict(name=name, year=1892, foundry="American Type Founders Company")
            return revival.gallery_title(m, profile, set(map(ord, chars)))

        capitals = " ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        roman = capitals + capitals.lower()
        self.assertEqual(title("Scroll Initials", capitals), ("Scroll Initials", False))
        self.assertEqual(title("Scroll Initials", capitals, gallery_title="capitals"),
                         ("SCROLL INITIALS", True))
        self.assertEqual(title("Scroll Initials", roman), ("Scroll Initials", True))
        self.assertEqual(title("Roman", roman, gallery_title="neutral"), ("Roman", False))
        self.assertEqual(title("American Type Founders Company Roman 1892", capitals + "0"),
                         ("ROMAN", True))
        self.assertEqual(title("Map Type 1892", roman), ("Map Type", True))
        self.assertEqual(title("Roman No. 2 1892", roman + "2"), ("Roman No 2", True))
        self.assertEqual(title("Roman No. 2 1892", roman + ".2"), ("Roman No. 2", True))
        self.assertEqual(title("Roman No. 2 1892", roman + "."), ("Roman No. 2", False))
        self.assertEqual(title("A & B", roman, gallery_title="capitals"), ("A & B", False))
        self.assertEqual(title("Figures", " 0123456789"), ("Figures", False))

    def test_gallery_provides_a_second_source_for_failed_font_requests(self):
        page = revival.catalog_outputs()["index.html"]
        url = "collection/johnson-1892/web/Johnson1892-Regular.woff2"
        self.assertIn(f'src:url("{url}") format("woff2"),url("{url}?retry=1") format("woff2")', page)
        self.assertIn(f'download href="{url}"', page)

    def test_gallery_title_size_uses_visible_capitals_and_preserves_full_name(self):
        with TTFont(self.family / "fonts/Johnson1892-Regular.otf") as font:
            scale = revival.gallery_title_scale(font, "Johnson")
            initial = font["CFF "].cff.topDictIndex[0].CharStrings[font.getBestCmap()[ord("J")]]
            _, bottom, _, top = initial.calcBounds(font.getGlyphSet())
            height = (top - bottom) / font["head"].unitsPerEm
            self.assertAlmostEqual(scale * height, 0.7, places=3)
            self.assertEqual(revival.gallery_title_scale(font, "1892"), 1)

        page = revival.catalog_outputs()["index.html"]
        self.assertIn('<h2 aria-label="Johnson 1892"', page)
        self.assertIn('>Johnson</h2>', page)
        self.assertIn('--title-scale:', page)
        revival.write_json(self.family / "source/proof.json", {"gallery_title": "neutral"})
        page = revival.catalog_outputs()["index.html"]
        self.assertIn("Name set in Scotch Roman No. 17", page)
        self.assertIn('<h2 aria-label="Johnson 1892">Johnson</h2>', page)
        self.assertIn('class="type-sample" style="font-family:\'johnson-1892\',serif"', page)

    def test_capitals_without_lowercase_aliases_keep_full_specimen_title(self):
        from fontTools import subset
        m = revival.metadata(self.family)
        file = self.family / 'fonts/Johnson1892-Regular.ttf'
        original = file.read_bytes()
        for lowercase in ('', 'abcdefghijklmnopqrstuvwxyz'):
            with self.subTest(lowercase=bool(lowercase)):
                characters = ' ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789' + lowercase
                m.update(character_set=characters, character_style='capitals-only')
                with TTFont(io.BytesIO(original)) as font:
                    selection = subset.Subsetter()
                    selection.populate(unicodes=map(ord, characters))
                    selection.subset(font)
                    font.save(file)
                with patch.object(revival, 'fit_pdf', wraps=revival.fit_pdf) as fit:
                    revival.specimen(self.family, m)
                expected = m['name'] if lowercase else m['name'].upper()
                self.assertEqual(fit.call_args_list[0].args[1], expected)
                self.assertEqual(fit.call_args_list[4].args[1], '0123456789')

    def test_icon_artwork_reuse_does_not_skip_typeface_rebuilds(self):
        revival.build_family(self.family)
        revival.build_catalog()
        with patch.object(revival, 'build_family', wraps=revival.build_family) as build:
            revival.check(reuse_artwork=True)
        self.assertEqual(build.call_count, 1)
        self.assertFalse(build.call_args.kwargs['reuse_artwork'])
        revival.export_glyph(Namespace(id='johnson-1892', character='j'))
        edit = self.family / 'source/glyphs/j.json'
        data = json.loads(edit.read_text())
        data['advance_width'] += 20
        revival.write_json(edit, data)
        (self.family / 'SHA256SUMS.txt').write_text(revival.checksums(self.family))
        with self.assertRaisesRegex(ValueError, 'rebuild differs'):
            revival.check(reuse_artwork=True)

    def test_source_proof_uses_the_tracing_orientation_without_cleanup(self):
        image = Image.new('RGB', (2, 3), 'white')
        image.putpixel((1, 0), (255, 0, 0))
        image.save(self.family / 'reference/rotated-test.png')
        revival.write_json(self.family / 'source/tracing.json', {
            'review_characters': 'A',
            'glyphs': {'A': {'file': 'reference/rotated-test.png',
                             'box': [0, 0, 2, 3], 'rotation': 90,
                             'erase': [[0, 0, 2, 3]]}},
        })
        revival.write_json(self.family / 'source/companions.json', {'glyphs': {}})
        observed = []
        reader = revival.ImageReader

        def capture(crop):
            observed.append((crop.size, crop.getpixel((0, 0))))
            return reader(crop)

        with patch.object(revival, 'ImageReader', side_effect=capture):
            revival.source_review(self.family, revival.metadata(self.family))
        self.assertEqual(observed, [((3, 2), (255, 0, 0))])

    def test_source_proof_pairs_pen_drawing_with_its_later_impression(self):
        filename = 'reference/impression.png'
        Image.new('RGB', (9, 7), 'white').save(self.family / filename)
        recipe = {'review_characters': 'AB',
                  'glyphs': {ch: {'file': filename, 'box': [0, 0, 2, 3]} for ch in 'AB'},
                  'review_crops': {'A': {'file': filename, 'box': [2, 0, 9, 6], 'rotation': 90}}}
        manifest = self.family / 'source/tracing.json'
        revival.write_json(manifest, recipe)
        revival.write_json(self.family / 'source/companions.json', {'glyphs': {}})
        m = revival.metadata(self.family)
        with self.assertRaisesRegex(ValueError, 'Undocumented review crop'):
            revival.source_review(self.family, m)
        m['sources'].append({'file': filename})
        with patch.object(revival.canvas.Canvas, 'drawImage') as draw:
            revival.source_review(self.family, m)
        self.assertEqual([call.args[0].getSize() for call in draw.call_args_list], [(6, 7), (2, 3)])
        self.assertEqual(json.loads(manifest.read_text()), recipe)

    def test_catalog_render_is_read_only(self):
        revival.build_catalog()
        before = {name: (self.root / name).read_bytes() for name in ("catalog.json", "index.html")}
        m = json.loads((self.family / "font.json").read_text())
        m["sample_text"] = "A fresh & different sample"
        revival.write_json(self.family / "font.json", m)
        outputs = revival.catalog_outputs()
        self.assertIn("A fresh &amp; different sample", outputs["index.html"])
        self.assertEqual(m["sample_text"], json.loads(outputs["catalog.json"])["families"][0]["sample_text"])
        for name, content in before.items():
            self.assertEqual(content, (self.root / name).read_bytes())
        self.assertEqual(self.root, revival.ROOT)

    def test_single_family_check_still_rejects_stale_gallery(self):
        revival.build_family(self.family)
        revival.build_catalog()
        with (self.root / "index.html").open("a") as out:
            out.write("<!-- stale -->")
        with self.assertRaisesRegex(ValueError, "index.html is stale"):
            revival.check("johnson-1892")
        self.assertEqual(self.root, revival.ROOT)

    def test_source_change_requires_rebuilt_outputs(self):
        revival.build_family(self.family)
        revival.build_catalog()
        revival.export_glyph(Namespace(id="johnson-1892", character="j"))
        path = self.family / "source/glyphs/j.json"
        data = json.loads(path.read_text())
        data["advance_width"] += 20
        revival.write_json(path, data)
        (self.family / "SHA256SUMS.txt").write_text(revival.checksums(self.family))
        with self.assertRaisesRegex(ValueError, "rebuild differs"):
            revival.check()

    def test_glyph_edit_reaches_all_formats_and_preserves_other_glyphs(self):
        old = TTFont(self.family / "fonts/Johnson1892-Regular.otf")
        p = RecordingPen(); old.getGlyphSet()["a"].draw(p)
        old_a = p.value
        revival.export_glyph(Namespace(id="johnson-1892", character="j"))
        path = self.family / "source/glyphs/j.json"
        data = json.loads(path.read_text())
        data["advance_width"] += 17
        revival.write_json(path, data)
        with self.assertRaisesRegex(ValueError, "already exists"):
            revival.export_glyph(Namespace(id="johnson-1892", character="j"))
        revival.build_family(self.family)
        revival.validate_family(self.family)
        font = TTFont(self.family / "fonts/Johnson1892-Regular.otf")
        self.assertEqual(data["advance_width"], font["hmtx"].metrics["j"][0])
        p = RecordingPen(); font.getGlyphSet()["a"].draw(p)
        self.assertEqual(old_a, p.value)
        self.assertEqual(old.getBestCmap(), font.getBestCmap())
        for tag in ("GPOS", "GSUB"):
            if tag in old:
                self.assertEqual(old[tag].compile(old), font[tag].compile(font))

    def test_empty_visible_glyph_is_rejected(self):
        revival.write_json(self.family / "source/glyphs/a.json", {
            "glyph": "a", "advance_width": 200, "path": "", "notes": "Broken input for regression test"})
        revival.build_family(self.family)
        with self.assertRaisesRegex(ValueError, "empty visible character"):
            revival.validate_family(self.family)

    def test_restricted_embedding_is_rejected(self):
        path = self.family / "fonts/Johnson1892-Regular.otf"
        font = TTFont(path, recalcTimestamp=False)
        font["OS/2"].fsType = 4
        font.save(path)
        with self.assertRaisesRegex(ValueError, "embedding must be unrestricted"):
            revival.validate_family(self.family)

    def test_stale_copyright_is_rejected_in_name_and_cff_metadata(self):
        path = self.family / "fonts/Johnson1892-Regular.otf"
        original = path.read_bytes()
        for table in ("name", "CFF "):
            with self.subTest(table=table):
                path.write_bytes(original)
                font = TTFont(path, recalcTimestamp=False)
                if table == "name":
                    font["name"].setName("An obsolete copyright notice", 0, 3, 1, 0x409)
                else:
                    font["CFF "].cff.topDictIndex[0].Copyright = "An obsolete copyright notice"
                font.save(path)
                font.close()
                with self.assertRaisesRegex(ValueError, "copyright.*mismatch"):
                    revival.validate_family(self.family)

    def test_comparison_embeds_both_revisions_of_the_same_family(self):
        before = self.root / "before.ttf"
        after = self.family / "fonts/Johnson1892-Regular.ttf"
        shutil.copyfile(after, before)
        revival.export_glyph(Namespace(id="johnson-1892", character="j"))
        path = self.family / "source/glyphs/j.json"
        data = json.loads(path.read_text())
        data["path"] = "M20 0 L120 0 L120 700 L20 700 Z"
        revival.write_json(path, data)
        revival.build_family(self.family)
        proof = self.root / "comparison.pdf"
        revival.comparison(Namespace(id="johnson-1892", before=before, text="j ij ji", output=proof))
        data = proof.read_bytes()
        self.assertNotEqual(revival.digest(before), revival.digest(after))
        for font in (before, after):
            self.assertIn(revival.digest(font)[:12].encode(), data)

        # A later comparison in the same process must not reuse the first
        # comparison's registered font aliases.
        second_before = self.root / "second-before.ttf"
        shutil.copyfile(after, second_before)
        data = json.loads(path.read_text())
        data["path"] = "M20 0 L220 0 L220 700 L20 700 Z"
        revival.write_json(path, data)
        revival.build_family(self.family)
        second_proof = self.root / "second-comparison.pdf"
        revival.comparison(Namespace(id="johnson-1892", before=second_before,
                                     text="j ij ji", output=second_proof))
        for font in (second_before, after):
            self.assertIn(revival.digest(font)[:12].encode(), second_proof.read_bytes())

    def test_comparison_checks_each_sample_against_its_own_character_map(self):
        before = self.root / "before.ttf"
        with TTFont(self.family / "fonts/Johnson1892-Regular.ttf") as font:
            for subtable in font["cmap"].tables:
                if subtable.isUnicode():
                    subtable.cmap.pop(ord("j"), None)
            font.save(before)
        args = Namespace(id="johnson-1892", before=before, text="ij",
                         output=self.root / "new-letter.pdf")
        with self.assertRaisesRegex(ValueError, "absent from .*before.ttf"):
            revival.comparison(args)
        args.before_text = "i"
        with patch.object(revival, "fit_pdf", wraps=revival.fit_pdf) as fit:
            revival.comparison(args)
        self.assertEqual([call.args[1] for call in fit.call_args_list], ["i"] * 3 + ["ij"] * 3)
        args.text = "\U0010ffff"
        with self.assertRaisesRegex(ValueError, "absent from .*Johnson1892-Regular.ttf"):
            revival.comparison(args)

    def test_reference_path_cannot_escape_family(self):
        m = json.loads((self.family / "font.json").read_text())
        m["sources"][0]["file"] = "../../LICENSE"
        revival.write_json(self.family / "font.json", m)
        with self.assertRaisesRegex(ValueError, "invalid reference path"):
            revival.metadata(self.family)

    def test_gallery_downloads_resolve(self):
        revival.build_catalog()
        paths = []

        class Links(HTMLParser):
            def handle_starttag(self, tag, attrs):
                for key, value in attrs:
                    if key in ("href", "src") and value.startswith("collection/"):
                        paths.append(value)

        Links().feed((self.root / "index.html").read_text())
        self.assertGreaterEqual(len(paths), 4)
        for path in paths:
            self.assertTrue((self.root / path).is_file(), path)


if __name__ == "__main__":
    unittest.main()
