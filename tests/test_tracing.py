"""Source-preparation invariants, without requiring Potrace in release CI."""

import json
import importlib.util
import io
import string
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import trace_specimen as tracing


class TracingTests(unittest.TestCase):
    def test_registered_impressions_recover_missing_ink_at_a_measured_offset(self):
        first = Image.new('L', (20, 18), 218)
        first.putpixel((4, 6), 19)
        second = Image.new('L', (22, 20), 227)
        second.putpixel((11, 10), 50)
        second.putpixel((13, 11), 41)
        donor = dict(file='b.png', box=[6, 4, 18, 17], levels=[50, 227],
                     affine=[1, 0, 2, 0, 1, 1], weight=0, recovery=[1, 1],
                     erase=[[7, 7, 7, 7]])
        spec = dict(levels=[19, 218], donors=[donor])
        entry = dict(box=[3, 4, 14, 16], registration=spec)
        before = [im.tobytes() for im in [first, second]]
        result, recipe = tracing.registered_image([first, second], entry)
        self.assertEqual([0, 0, 11, 12], recipe['box'])
        self.assertEqual([3, 4, 14, 16], entry['box'])
        self.assertEqual(0, result.getpixel((1, 2)))
        self.assertEqual(0, result.getpixel((3, 5)))
        self.assertEqual(2, result.tobytes().count(b'\x00'))
        self.assertEqual(255, result.getpixel((10, 11)))
        self.assertEqual(before, [im.tobytes() for im in [first, second]])
        spec['scale'] = 2
        larger, scaled = tracing.registered_image([first, second], entry)
        self.assertEqual([0, 0, 22, 24], scaled['box'])
        self.assertLess(larger.getpixel((6, 10)), 130)
        self.assertEqual(255, larger.getpixel((10, 12)))

    def test_registration_cache_uses_current_donor_contents(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'source').mkdir()
            (root / 'reference').mkdir()
            page = Image.new('L', (8, 8), 255)
            page.save(root / 'reference/a.png')
            donor = root / 'reference/b.png'
            page.save(donor)
            crop = dict(box=[0, 0, 8, 8], levels=[0, 255])
            partner = dict(**crop, file=donor.name, affine=[1, 0, 0, 0, 1, 0], weight=1)
            entry = dict(file='reference/a.png', box=crop['box'],
                         registration=dict(levels=crop['levels'], donors=[partner]))
            (root / 'source/tracing.json').write_text(json.dumps({'glyphs': {'A': entry}}))
            (root / 'source/companions.json').write_text('{"glyphs": {}, "aliases": {}}')
            with (patch.object(tracing, 'require_potrace'),
                  patch.object(tracing.fontrevival, 'metadata', return_value={}),
                  patch.object(tracing, 'trace', return_value={}) as trace,
                  patch.object(tracing, 'assemble')):
                def prepare():
                    tracing.prepare(root, root / 'test.otf', 'potrace', cache=root / 'cache')
                prepare()
                prepare()
                self.assertEqual(1, trace.call_count)
                self.assertEqual(255, trace.call_args.args[0].getpixel((3, 4)))
                page.putpixel((3, 4), 0)
                page.save(donor)
                prepare()
                self.assertEqual(2, trace.call_count)
                self.assertEqual(0, trace.call_args.args[0].getpixel((3, 4)))

    def test_registered_frame_keeps_each_measured_edge_and_requires_ink(self):
        page = Image.new('L', (69, 66), 255)
        frame = dict(corners=[[4, 3], [65, 3], [65, 62], [4, 62]], square=True,
                     rules=[[1, 10], [2, 20], [3, 30], [4, 40]])
        with self.assertRaisesRegex(ValueError, 'visible printed edge'):
            tracing.registered_frame(page, frame)
        ImageDraw.Draw(page).rectangle((4, 3, 64, 61), outline=120)
        page.putpixel((34, 31), 12)
        before = page.tobytes()
        result = tracing.registered_frame(page, frame)
        self.assertEqual((60, 60), result.size)
        for i, (width, tone) in enumerate(frame['rules']):
            side = result.rotate(i * 90, expand=True)
            self.assertEqual(tone, side.getpixel((30, width - 1)))
            self.assertGreater(side.getpixel((30, width)), 100)
        self.assertEqual(before, page.tobytes())
        self.assertLess(result.crop((20, 20, 40, 40)).getextrema()[0], 200)
        rectangle = dict(corners=[[4, 3], [64, 3], [64, 43], [4, 43]])
        self.assertEqual((60, 40), tracing.registered_frame(page, rectangle).size)
        with self.assertRaisesRegex(ValueError, 'nearly equal'):
            tracing.registered_frame(page, rectangle | {'square': True})

    def test_registration_rejects_invalid_references_and_geometry(self):
        page = Image.new('L', (10, 10), 255)
        box = [0, 0, 8, 8]
        donor = dict(file='b.png', box=box, levels=[51, 214],
                     affine=[1, 0, 0, 0, 1, 0], weight=.2)
        def recipe(**changes):
            return dict(box=box, registration=dict(levels=[0, 250], donors=[donor | changes]))
        for name in ('../ink.png', '/ink.png', '', '..'):
            with self.assertRaises(ValueError):
                list(tracing.impression_files(Path('reference/a.png'), recipe(file=name)))
        for changes in [dict(box=[0, 0, 11, 9]), dict(levels=[71, 70]), dict(weight=-.1),
                        dict(affine=[1, 0, 0, 0, -1, 0]), dict(affine=[1, 0, 0, 0, 0, 0])]:
            with self.assertRaises(ValueError):
                tracing.registered_image([page, page], recipe(**changes))

    def test_pale_foil_retains_contrast_after_turn_and_erasure(self):
        image = Image.new('L', (42, 38), 37)
        draw = ImageDraw.Draw(image)
        draw.rectangle((12, 9, 18, 18), fill=211)
        draw.rectangle((22, 7, 25, 22), fill=138)
        before = image.tobytes()
        normal = image.point(lambda p: 255 - p)
        entry = dict(box=[6, 3, 32, 25], rotation=90, blur=0, threshold=145,
                     component_min_area=4, erase=[[10, 8, 12, 14]])
        for settings in ({}, {'monochrome_threshold_regions': [
                dict(threshold=90, points_fraction=[[0.5, 0], [1, 0], [1, 1], [0.5, 1]])]},
                {'monochrome_adaptive_threshold':
                    dict(radius=3, offset=4, minimum=98, maximum=170)}):
            pos = entry | settings
            neg = pos | {'light_on_dark': True}
            expected = tracing.clean_crop(tracing.monochrome_image(normal, pos), pos)
            actual = tracing.clean_crop(tracing.monochrome_image(image, neg), neg)
            self.assertEqual(actual.tobytes(), expected.tobytes())
            self.assertEqual((0, 255), actual.getextrema())
        self.assertEqual(image.tobytes(), before)

    def test_square_frame_with_measured_corners_after_clearing_type(self):
        page = Image.new('L', (160, 100), 255)
        corners = [(19, 8), (143, 15), (138, 89), (15, 92)]
        pen = ImageDraw.Draw(page)
        pen.line(corners + [corners[0]], fill=30, width=3)
        pen.rectangle((45, 35, 56, 43), fill=0)
        pen.rectangle((79, 47, 85, 53), fill=160)
        initial = page.tobytes()
        entry = dict(box=[0, 0, *page.size], frame_corners=corners, blur=0,
                     fill_holes=0, erase=[[44, 34, 57, 44]], component_min_area=3)
        for tone in (100, 190):
            result = tracing.clean_crop(page, entry | {'threshold': tone})
            self.assertEqual((168, 108), result.size)
            for x in (32, 79, 132):
                for y in (14, 94):
                    self.assertEqual(0, result.getpixel((x + 4, y)))
            for y in (25, 55, 76):
                for x in (22, 146):
                    self.assertEqual(0, result.getpixel((x, y + 4)))
            self.assertEqual((255, 255), result.crop((39, 27, 70, 52)).getextrema())
            self.assertEqual(255 if tone < 160 else 0, result.getpixel((86, 53)))
        self.assertEqual(initial, page.tobytes())

    def test_repeat_clips_only_the_measured_interval_after_the_page_turn(self):
        strip = Image.new('L', (80, 40), 255)
        draw = ImageDraw.Draw(strip)
        draw.line((0, 5, 79, 13), fill=0, width=4)
        draw.rectangle((9, 16, 14, 20), fill=0)
        draw.rectangle((49, 20, 54, 24), fill=0)
        draw.rectangle((60, 21, 70, 27), fill=0)
        page = strip.transpose(Image.Transpose.ROTATE_270)
        entry = dict(box=[0, 0, *page.size], rotation=90, clip_to_frame=True,
                     frame_corners=[[17, 3], [57, 7], [57, 31], [17, 27]],
                     component_min_area=2, fill_holes=0, blur=0)
        tile = tracing.clean_crop(page, entry)
        self.assertEqual((48, 32), tile.size)
        for x in (4, 13, 43):
            self.assertEqual(0, tile.getpixel((x, 8)))
            self.assertEqual(255, tile.getpixel((x, 19)))
        self.assertEqual(0, tile.getpixel((38, 19)))
        for bad in ('true', 1, None):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                tracing.clean_crop(page, entry | {'clip_to_frame': bad})
        del entry['frame_corners']
        with self.assertRaises(ValueError):
            tracing.clean_crop(page, entry)

    def test_invalid_frame_measurements(self):
        page = Image.new('L', (20, 20), 255)
        for corners in ([], [[0, 0], [5, 4], [20, 9], [2, 7]],
                        [[1, 2], [14, 2], [2, 15], [14, 15]],
                        [[1, 1], [21, 1], [19, 19], [1, 19]],
                        [[0, 0], [19, 0], [19, float('nan')], [0, 19]]):
            with self.subTest(corners=corners), self.assertRaises(ValueError):
                tracing.rectify_frame(page, corners)

    def test_repeat_ink_uses_native_samples_before_erasure_without_chaining(self):
        page = Image.new('L', (18, 9), 255)
        page.putpixel((3, 3), 110)
        page.putpixel((8, 3), 15)
        original = page.tobytes()
        entry = dict(box=[1, 1, 17, 8], blur=0, fill_holes=0, component_min_area=1,
                     repeat_ink=[[2, 2, 4, 3, 6, 2], [6, 2, 8, 3, 10, 2]],
                     erase=[[2, 2, 3, 2]])
        light = tracing.clean_crop(page, entry | {'threshold': 120})
        dark = tracing.clean_crop(page, entry | {'threshold': 50})
        self.assertEqual([255, 0, 0, 255, 0], [light.getpixel((x+4, 6)) for x in (2, 6, 7, 10, 11)])
        self.assertEqual([255, 255, 0, 255, 0], [dark.getpixel((x+4, 6)) for x in (2, 6, 7, 10, 11)])
        self.assertEqual(page.tobytes(), original)
        for bad in ([2, 2, 2, 3, 4, 2], [0, 0, 2, 3, 15, 2], [1, 1, 2, 3, -1, 0],
                    [0, 0, 1, 8, 0, 0], [1, 1, 2, 2, 4], [1, 1, 2, 2, True, 2]):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                tracing.clean_crop(page, entry | {'repeat_ink': [bad]})

    def test_straight_rules_measure_the_leveled_unmodified_scan(self):
        page = Image.new('L', (95, 19), 212)
        draw = ImageDraw.Draw(page)
        draw.line((4, 9, 90, 9), fill=195)
        draw.line((4, 10, 26, 10), fill=190)
        draw.rectangle((41, 3, 51, 14), fill=0)
        original = page.tobytes()
        entry = dict(box=[0, 0, 95, 19], blur=0, fill_holes=0, threshold=140,
                     component_min_area=1, frame_corners=[[4, 3], [91, 3], [91, 16], [4, 16]],
                     straight_rules=[[4, 8, 41, 11, 4], [52, 8, 91, 11, 4]])
        result = tracing.clean_crop(page, entry)
        self.assertEqual(76 * 3 + 11 * 12, result.histogram()[0])
        self.assertEqual(page.tobytes(), original)
        # An ordinary threshold cannot distinguish this hairline.
        plain = {k: v for k, v in entry.items() if k != 'straight_rules'}
        self.assertEqual(11 * 12, tracing.clean_crop(page, plain).histogram()[0])
        for span in ([1, 3, 8, 5, 2], [4, 8, 41, 11, 3], [1, 8, 40, 11, 0],
                     [-1, 8, 25, 11, 3], [1, 8, 96, 11, 3], [1, 8, 15, 8, 2],
                     [1, 8, 10, 11, True], [1, 9], '12345', None):
            with self.subTest(span=span), self.assertRaises(ValueError):
                tracing.clean_crop(page, entry | {'straight_rules': entry['straight_rules'] + [span]})
        for change in (dict(straight_rules=None), dict(straight_rules=[]),
                       dict(erase=[[4, 9, 36, 10]]), dict(rule_joins=[[43, 8, 43, 12, 1]])):
            with self.subTest(change=change), self.assertRaises(ValueError):
                tracing.clean_crop(page, entry | change)
        del entry['frame_corners']
        with self.assertRaises(ValueError):
            tracing.clean_crop(page, entry)

    def test_rule_joins_use_ink_after_rotation_and_erasure_without_chaining(self):
        page = Image.new('L', (30, 30), 255)
        draw = ImageDraw.Draw(page)
        draw.line((5, 12, 10, 12), fill=0)
        draw.line((14, 12, 19, 12), fill=0)
        original = page.tobytes()
        entry = {'box': [5, 5, 20, 20], 'rotation': 90, 'blur': 0, 'fill_holes': 0,
                 'component_min_area': 1, 'rule_joins': [[7, 5, 7, 9, 1]]}
        result = tracing.clean_crop(page, entry)
        self.assertEqual(15, result.histogram()[0])
        self.assertEqual(original, page.tobytes())
        with self.assertRaisesRegex(ValueError, 'surviving black ink'):
            tracing.clean_crop(page, entry | {'erase': [[7, 5, 7, 5]]})
        for bad in ([7, 7, 7, 9, 1], [7, -1, 7, 9, 1], [7, 5, 7, 9, 0], [7, 5, 9, 1]):
            with self.subTest(join=bad), self.assertRaises(ValueError):
                tracing.clean_crop(page, entry | {'rule_joins': entry['rule_joins'] + [bad]})

    def test_gray_rule_joins_preserve_darker_ink_and_only_fill_the_measured_tone(self):
        page = Image.new('L', (19, 9), 255)
        draw = ImageDraw.Draw(page)
        draw.line((1, 4, 5, 4), fill=110)
        draw.line((13, 4, 17, 4), fill=135)
        draw.line((9, 2, 9, 6), fill=0)
        entry = dict(box=[0, 0, 19, 9], blur=0, fill_holes=0, component_min_area=1,
                     rule_joins=[[5, 4, 13, 4, 1]], rule_join_tone=135)
        for threshold, count in [(100, 5), (135, 10), (136, 21)]:
            with self.subTest(threshold=threshold):
                result = tracing.clean_crop(page, entry | {'threshold': threshold})
                self.assertEqual(count, result.histogram()[0])
        for tone in (134, 255, -1, 142.5, True):
            with self.subTest(tone=tone), self.assertRaises(ValueError):
                tracing.clean_crop(page, entry | {'rule_join_tone': tone})
        with self.assertRaises(ValueError):
            tracing.clean_crop(page, entry | {'erase': [[13, 4, 13, 4]]})

    def test_broken_mitre_meets_at_the_measured_intersection(self):
        page = Image.new('L', (20, 20), 255)
        draw = ImageDraw.Draw(page)
        draw.line((1, 3, 5, 3), fill=0)
        draw.line((12, 10, 12, 18), fill=0)
        join = [5, 3, 12, 3, 12, 10, 1]
        entry = dict(box=[0, 0, 20, 20], blur=0, fill_holes=0, rule_joins=[join])
        result = tracing.clean_crop(page, entry)
        self.assertEqual(27, result.histogram()[0])
        self.assertEqual(255, page.getpixel((12, 3)))
        for extra in ([12, 3, 5, 3, 1], [5, 3, 12, -1, 12, 10, 1], [5, 3, 12, 3, 12, 9, 1]):
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                tracing.clean_crop(page, entry | {'rule_joins': [join, extra]})

    def test_monochrome_adjustment_retains_faint_strokes_without_moving_native_frame(self):
        image = Image.new('L', (50, 30), 255)
        draw = ImageDraw.Draw(image)
        draw.rectangle((8, 10, 42, 12), fill=185)
        draw.rectangle((20, 15, 30, 20), fill=50)
        entry = {'box': [5, 5, 45, 25], 'threshold': 150, 'frame_threshold': 210,
                 'blur': 0, 'fill_holes': 0, 'component_min_area': 1, 'height': 1800,
                 'monochrome_adaptive_threshold':
                     {'radius': 6, 'offset': 3, 'minimum': 75, 'maximum': 215}}
        adjusted = tracing.monochrome_image(image, entry)
        self.assertLess(adjusted.getpixel((15, 11)), 150)
        self.assertGreaterEqual(adjusted.getpixel((15, 7)), 150)
        self.assertEqual(185, image.getpixel((15, 11)))
        masks = []
        rec = RecordingPen(); parse_path('M0 0H100V100H0Z', rec)
        def capture(mask, *args):
            masks.append(mask.copy()); return rec
        with patch.object(tracing, 'trace_mask', side_effect=capture):
            tracing.trace(image, entry, 'potrace')
        native_frame = tracing.clean_crop(image, entry | {'threshold': 210})
        self.assertEqual(native_frame.tobytes(), masks[1].tobytes())

    def test_regional_threshold_uses_crop_coordinates_and_leaves_other_ink_unchanged(self):
        image = Image.new('L', (30, 30), 180)
        entry = {'box': [10, 10, 30, 30], 'threshold': 150,
                 'monochrome_threshold_regions': [
                     {'points_fraction': [[0, 0], [.4, 0], [.4, 1], [0, 1]],
                      'threshold': 210}]}
        adjusted = tracing.monochrome_image(image, entry)
        self.assertLess(adjusted.getpixel((12, 20)), 150)
        self.assertEqual(180, adjusted.getpixel((25, 20)))
        self.assertEqual(180, adjusted.getpixel((5, 20)))

    def test_border_cleanup_preserves_shared_joins_unless_clipping_is_explicit(self):
        # A detached neighbour and a crossing shared stroke. Removing a whole
        # neighbour must not accidentally trim the surviving ornament.
        original = 'M0 0H100V100H0Z M110 20H120V30H110Z'
        result, removed = tracing.clean_border_regions(original, [[90, 10, 130, 40]])
        self.assertEqual(removed, 1)
        bounds = BoundsPen(None); parse_path(result, bounds)
        self.assertEqual(bounds.bounds, (0, 0, 100, 100))

    @unittest.skipUnless(importlib.util.find_spec('pathops'), 'optional source-preparation dependency')
    def test_explicit_border_clip_trims_a_connected_neighbour(self):
        original = 'M0 0H100V100H0Z M110 20H120V30H110Z'
        clipped, _ = tracing.clean_border_regions(original, [[90, -10, 130, 110]], clip=True)
        bounds = BoundsPen(None); parse_path(clipped, bounds)
        self.assertEqual(bounds.bounds, (0, 0, 90, 100))

    def test_retrace_rotation_matches_initial_cff_line_specialization(self):
        import math
        angle = math.radians(.571)
        matrix = [math.cos(angle), math.sin(angle), -math.sin(angle), math.cos(angle), 3, 2]
        traced = {'path': 'M0 0H20H40V40H0Z', 'advance_width': 100}
        canonical = traced | {'path': 'M0 0H40V40H0Z'}
        self.assertEqual(tracing.transform_drawing(canonical, matrix),
                         tracing.transform_traced_drawing(traced, matrix))

    def test_post_trace_rotation_preserves_contours_advance_and_tone_registration(self):
        import math
        angle = math.radians(1.5)
        matrix = [math.cos(angle), math.sin(angle), -math.sin(angle), math.cos(angle), 10, -5]
        solid = {'path': 'M20 10H100V80H20Z M50 40Z', 'advance_width': 200}
        tone = {'path': 'M20 10H60V80H20Z', 'advance_width': 200}
        result = tracing.transform_drawing(solid, matrix)
        layer = tracing.transform_drawing(tone, matrix)
        first, second = RecordingPen(), RecordingPen()
        parse_path(result['path'], first); parse_path(layer['path'], second)
        self.assertEqual(first.value[0], second.value[0])
        self.assertEqual(first.value[3], second.value[3])
        self.assertEqual(2, sum(op == 'moveTo' for op, _ in first.value))
        self.assertEqual(200, result['advance_width'])
        self.assertTrue(result['preserve_coordinates'])
        x, y = first.value[0][1][0]
        self.assertAlmostEqual(x, 20 * matrix[0] + 10 * matrix[2] + 10, delta=1/128)
        self.assertAlmostEqual(y, 20 * matrix[1] + 10 * matrix[3] - 5, delta=1/128)
        for invalid in ([1, 0], [1, 0, 0, 1, float('nan'), 0]):
            with self.assertRaises(ValueError):
                tracing.transform_drawing(solid, invalid)

    def test_caption_cleanup_removes_only_wholly_contained_contours(self):
        path = 'M0 0H20V20H0Z M50 50H52V52H50Z M54 54Z M54 54H60V60H54Z'
        result, removed = tracing.erase_disconnected_contours(path, [[49, 49, 55, 55]])
        self.assertEqual(2, removed)
        pen = RecordingPen(); parse_path(result, pen)
        self.assertEqual(2, sum(op == 'moveTo' for op, _ in pen.value))
        bounds = BoundsPen(None); parse_path(result, bounds)
        self.assertEqual((0, 0, 60, 60), bounds.bounds)

    def test_native_tone_bands_partition_pixels_before_curve_fitting(self):
        image = Image.new('L', (60, 40), 255)
        draw = ImageDraw.Draw(image)
        for x, gray in [(5, 90), (20, 150), (35, 185)]:
            draw.rectangle((x, 5, x+10, 35), fill=gray)
        entry = {'box': [0, 0, 60, 40], 'blur': 0, 'fill_holes': 0,
                 'component_min_area': 1, 'height': 1800,
                 'multitone': {'separation': 'native-mask-bands',
                               'thresholds': {'primary': 135, 'secondary': 170, 'tertiary': 200}}}
        masks = []
        rec = RecordingPen(); parse_path('M0 0H100V100H0Z', rec)
        def capture(mask, *args):
            masks.append(mask.copy()); return rec
        layers = [{'glyph': role, 'role': role} for role in ('primary', 'secondary', 'tertiary')]
        with patch.object(tracing, 'trace_mask', side_effect=capture), \
             patch.dict(sys.modules, {'pathops': None}):
            tracing.trace_tones(image, entry, layers, 'potrace')
        bands = masks[-3:]
        expected = tracing.clean_crop(image, entry | {'threshold': 200})
        for pixels in zip(*(im.tobytes() for im in bands), expected.tobytes()):
            self.assertEqual(sum(p == 0 for p in pixels[:3]), int(pixels[3] == 0))

    def test_unrounded_tone_separation_keeps_fitted_curves_until_final_output(self):
        try:
            import outline_geometry
            import pathops
        except ImportError:
            self.skipTest('Optional tracing geometry dependencies are unavailable')
        rec = RecordingPen()
        parse_path('M0 0L300 600L900 700L1100 0Z', rec)
        entry = {'box': [0, 0, 20, 20], 'height': 1800,
                 'max_ink_dimension': 1800, 'fill_holes': 0,
                 'multitone': {'round_inputs': False,
                               'thresholds': {'primary': 135}}}
        observed = []
        original = outline_geometry.boolean_op
        def capture(first, second, operation):
            observed.append(first.bounds)
            return original(first, second, operation)
        with patch.object(tracing, 'trace_mask', return_value=rec), \
             patch.object(outline_geometry, 'boolean_op', side_effect=capture):
            result = tracing.trace_tones(Image.new('L', (20, 20), 0), entry,
                                         [{'glyph': 'tone', 'role': 'primary'}], 'potrace')
        self.assertNotEqual(round(observed[0][3]), observed[0][3])
        bounds = BoundsPen(None)
        parse_path(result['tone']['path'], bounds)
        self.assertEqual(round(observed[0][3]), bounds.bounds[3])

    def test_sideways_cut_rotation_preserves_all_ink(self):
        image = Image.new('L', (28, 18), 255)
        draw = ImageDraw.Draw(image)
        draw.rectangle((3, 3, 7, 13), fill=0)
        draw.rectangle((8, 10, 24, 13), fill=0)
        entry = {'box': [0, 0, 28, 18], 'blur': 0, 'fill_holes': 0}
        original = tracing.clean_crop(image, entry)
        for angle in (90, 180, 270):
            rotated = tracing.clean_crop(image, entry | {'rotation': angle})
            self.assertEqual(rotated.tobytes(), original.rotate(angle, expand=True).tobytes())
        with self.assertRaises(ValueError):
            tracing.clean_crop(image, entry | {'rotation': 45})

    def test_local_paper_correction_recovers_faint_ink_without_paper(self):
        image = Image.new('L', (60, 30))
        for x in range(60):
            paper = 195 + x // 2
            for y in range(30):
                image.putpixel((x, y), paper - 40 if 8 <= y <= 10 else paper)
        cleaned = tracing.clean_crop(image, {
            'box': [0, 0, 60, 30], 'blur': 0,
            'threshold': 225, 'paper_normalization_radius': 6,
            'component_min_area': 2, 'fill_holes': 0})
        for x in (5, 30, 55):
            self.assertEqual(0, cleaned.getpixel((x + 4, 13)))
            self.assertEqual(255, cleaned.getpixel((x + 4, 24)))

    def test_wide_icon_fits_without_stretching_and_centres_vertically(self):
        drawing = RecordingPen()
        parse_path('M20 30H220V80H20Z', drawing)
        transform, advance = tracing.trace_transform(drawing, {
            'height': 1800, 'max_ink_dimension': 1800,
            'center_vertical': True, 'bearings': [64, 64]})
        bounds = BoundsPen(None)
        drawing.replay(TransformPen(bounds, transform))
        self.assertEqual((64, 675, 1864, 1125), bounds.bounds)
        self.assertEqual(1928, advance)

    def test_cleanup_removes_dirt_and_repairs_speck_without_filling_counter(self):
        image = Image.new('L', (40, 40), 255)
        draw = ImageDraw.Draw(image)
        draw.rectangle((5, 5, 28, 35), fill=0)
        draw.rectangle((11, 12, 21, 26), fill=255)
        draw.point((7, 7), fill=255)
        draw.point((33, 3), fill=0)
        cleaned = tracing.clean_crop(image, {'box': [0, 0, 40, 40], 'blur': 0})
        self.assertEqual(0, cleaned.getpixel((11, 11)))
        self.assertEqual(255, cleaned.getpixel((37, 7)))
        self.assertEqual(255, cleaned.getpixel((20, 24)))

    def test_empty_crop_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'No ink'):
            tracing.clean_crop(Image.new('L', (20, 20), 255), {'box': [0, 0, 20, 20]})

    def test_detached_dot_survives_explicit_component_cleanup(self):
        image = Image.new('L', (30, 40), 255)
        draw = ImageDraw.Draw(image)
        draw.rectangle((10, 16, 16, 36), fill=0)
        draw.rectangle((10, 3, 16, 9), fill=0)
        draw.point((26, 2), fill=0)
        entry = {'box': [0, 0, 30, 40], 'blur': 0, 'component_min_area': 5}
        cleaned = tracing.clean_crop(image, entry)
        self.assertEqual(0, cleaned.getpixel((17, 9)))
        self.assertEqual(0, cleaned.getpixel((17, 25)))
        self.assertEqual(255, cleaned.getpixel((30, 6)))
        with self.assertRaisesRegex(ValueError, 'No components survive'):
            tracing.clean_crop(image, entry | {'component_min_area': 1000})

    def test_potrace_y_up_geometry_keeps_baseline_and_bearings(self):
        # Potrace's display group flips y; font outlines must not inherit it.
        def fake_potrace(command, **kwargs):
            Path(command[command.index('--output')+1]).write_text(
                '<svg xmlns="http://www.w3.org/2000/svg">'
                '<g transform="translate(0,200) scale(.1,-.1)">'
                '<path d="M0 0H1000V2000H0Z"/></g></svg>')
        with patch.object(tracing.subprocess, 'run', side_effect=fake_potrace):
            glyph = tracing.trace(Image.new('L', (20, 20), 0), {
                'box': [0, 0, 20, 20], 'height': 700, 'y_min': -10,
                'bearings': [40, 50]}, 'potrace')
        bounds = BoundsPen(None)
        parse_path(glyph['path'], bounds)
        self.assertEqual((40, -10, 390, 690), bounds.bounds)
        self.assertEqual(440, glyph['advance_width'])
        with patch.object(tracing.subprocess, 'run', side_effect=fake_potrace):
            glyph = tracing.trace(Image.new('L', (20, 20), 0), {
                'box': [0, 0, 20, 20], 'height': 700, 'y_min': -10,
                'advance_width': 600, 'center': True}, 'potrace')
        bounds = BoundsPen(None)
        parse_path(glyph['path'], bounds)
        self.assertEqual((125, -10, 475, 690), bounds.bounds)
        self.assertEqual(600, glyph['advance_width'])
        with patch.object(tracing.subprocess, 'run', side_effect=fake_potrace):
            glyph = tracing.trace(Image.new('L', (20, 20), 0), {
                'box': [0, 0, 20, 20], 'height': 700, 'y_min': -10,
                'ink_width': 280, 'bearings': [24, 24], 'advance_width': 328}, 'potrace')
        bounds = BoundsPen(None)
        parse_path(glyph['path'], bounds)
        self.assertEqual((24, -10, 304, 690), bounds.bounds)
        self.assertEqual(328, glyph['advance_width'])

    def test_mixed_case_monospaced_master_and_ttf_preserve_cells(self):
        glyphs = {chr(cp): {'advance_width': 720, 'path': 'M40 0H540V700H40Z'}
                  for cp in range(32, 127)}
        glyphs[' ']['path'] = ''
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / 'mono.otf'
            tracing.assemble(REPO / 'collection/remington-1888', glyphs, {}, output,
                             metrics={'monospaced': True, 'x_height': 480})
            with TTFont(output) as font:
                cmap = font.getBestCmap()
                self.assertNotEqual(cmap[ord('a')], cmap[ord('A')])
                self.assertEqual(480, font['OS/2'].sxHeight)
                self.assertEqual({720}, {w for w, lsb in font['hmtx'].metrics.values()})
                self.assertTrue(font['CFF '].cff.topDictIndex[0].isFixedPitch)
                self.assertTrue(tracing.fontrevival.to_truetype(font)['post'].isFixedPitch)
            glyphs['i']['advance_width'] = 200
            with self.assertRaisesRegex(ValueError, 'one advance width'):
                tracing.assemble(REPO / 'collection/remington-1888', glyphs, {}, output,
                                 metrics={'monospaced': True})

    def test_quadratic_conversion_covers_control_point_extents(self):
        family = REPO / 'collection/marine-1894'
        original = tracing.fontrevival.load_source(family, tracing.fontrevival.metadata(family))
        converted = tracing.fontrevival.to_truetype(original)
        stream = io.BytesIO()
        converted.save(stream)
        stream.seek(0)
        with TTFont(stream) as font:
            self.assertGreaterEqual(font['OS/2'].usWinAscent, font['head'].yMax)
            self.assertGreaterEqual(font['OS/2'].usWinDescent, -font['head'].yMin)

    def test_registered_icon_layers_keep_their_origin_after_conversion(self):
        family = REPO / 'collection/boston-cuts-1889'
        original = tracing.fontrevival.load_source(family, tracing.fontrevival.metadata(family))
        name = original.getBestCmap()[0xE000]
        # A curved edge whose control box extends well beyond its ink bound.
        from fontTools.pens.t2CharStringPen import T2CharStringPen
        pen = T2CharStringPen(1200, None)
        parse_path('M300 0C-100 500 700 500 300 1000H900V0Z', pen)
        top = original['CFF '].cff.topDictIndex[0]
        top.CharStrings[name] = pen.getCharString(private=top.Private, globalSubrs=top.GlobalSubrs)
        bounds = BoundsPen(None)
        parse_path('M300 0C-100 500 700 500 300 1000H900V0Z', bounds)
        original['hmtx'][name] = (1200, round(bounds.bounds[0]))
        converted = tracing.fontrevival.to_truetype(original, preserve_origins=True)
        stream = io.BytesIO(); converted.save(stream); stream.seek(0)
        with TTFont(stream) as font:
            glyphs = font.getGlyphSet(); actual = BoundsPen(glyphs)
            glyphs[name].draw(actual)
            for before, after in zip(bounds.bounds, actual.bounds):
                self.assertAlmostEqual(before, after, delta=1)
            self.assertEqual(font['hmtx'][name], (1200, font['glyf'][name].xMin))

    def test_master_encodes_capital_aliases_and_kerning(self):
        characters = string.ascii_uppercase + string.digits + string.punctuation + ' '
        glyphs = {ch: {'advance_width': 600, 'path': 'M40 0H540V700H40Z'} for ch in characters}
        glyphs[' ']['path'] = ''
        aliases = {ch: ch.upper() for ch in string.ascii_lowercase}
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / 'test.otf'
            tracing.assemble(REPO / 'collection/trinal-1888', glyphs, aliases, output,
                             'feature kern { pos A V -35; } kern;')
            with TTFont(output) as font:
                cmap = font.getBestCmap()
                self.assertTrue(set(range(32, 127)).issubset(cmap))
                self.assertEqual(cmap[ord('A')], cmap[ord('a')])
                self.assertIn('CFF ', font)
                self.assertIn('GPOS', font)
                self.assertEqual(0, font['OS/2'].fsType)
            del glyphs['?']
            with self.assertRaisesRegex(ValueError, 'Missing Basic Latin'):
                tracing.assemble(REPO / 'collection/trinal-1888', glyphs, aliases, output)

    def test_committed_crop_boxes_are_inside_the_references(self):
        for recipe in (REPO / 'collection').glob('*/source/tracing.json'):
            family = recipe.parents[1]
            slug = family.name
            manifest = json.loads((family / 'source/tracing.json').read_text())
            for character, entry in manifest['glyphs'].items():
                with self.subTest(family=slug, character=character), Image.open(family / entry['file']) as image:
                    left, top, right, bottom = entry['box']
                    self.assertTrue(0 <= left < right <= image.width)
                    self.assertTrue(0 <= top < bottom <= image.height)

    def test_limited_master_requires_exact_declared_letters_and_aliases(self):
        family = REPO / 'collection/trinal-1888'
        m = tracing.fontrevival.metadata(family)
        m.update(character_set=' Aa', character_set_notes='Observed capital and its alias.')
        drawings = {' ': {'path': '', 'advance_width': 300},
                    'A': {'path': 'M40 0H540V700H40Z', 'advance_width': 600}}
        with tempfile.TemporaryDirectory() as temp, patch.object(tracing.fontrevival, 'metadata', return_value=m):
            output = Path(temp) / 'limited.otf'
            tracing.assemble(family, drawings, {'a': 'A'}, output)
            with TTFont(output) as font:
                self.assertEqual(set(font.getBestCmap()), {32, 65, 97})
                self.assertEqual(font.getBestCmap()[65], font.getBestCmap()[97])
            with self.assertRaisesRegex(ValueError, 'coverage differs'):
                tracing.assemble(family, drawings, {}, output)
            with self.assertRaisesRegex(ValueError, 'coverage differs'):
                tracing.assemble(family, drawings | {'B': drawings['A']}, {'a': 'A'}, output)


if __name__ == '__main__':
    unittest.main()
