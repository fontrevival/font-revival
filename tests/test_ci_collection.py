import importlib.util
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest import mock

SPEC = importlib.util.spec_from_file_location('ci_collection', Path(__file__).resolve().parents[1] / 'scripts/ci_collection.py')
ci = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ci)


class CollectionSelectionTests(unittest.TestCase):
    families = ['first-1880', 'second-1890']

    def test_proof_revision_checks_only_its_family(self):
        plan = ci.select_checks(['collection/first-1880/specimens/specimen.pdf',
                                 'collection/first-1880/SHA256SUMS.txt'], self.families)
        self.assertEqual(plan, {'full': False, 'families': ['first-1880'], 'gallery': False, 'tests': True})

    def test_shared_tools_and_manual_audits_select_every_family(self):
        for path in ('scripts/fontrevival.py', 'scripts/svg_paths.py', 'requirements.txt', '.python-version',
                     'LICENSE', 'OFL.txt', 'FONT-LICENSES.txt', '.github/workflows/check.yml'):
            with self.subTest(path=path):
                plan = ci.select_checks([path], self.families)
                self.assertTrue(plan['full'])
                self.assertTrue(plan['gallery'])
                self.assertEqual(plan['families'], self.families)
        self.assertTrue(ci.select_checks([], self.families, full=True)['full'])

    def test_preparation_dependencies_run_tests_without_rebuilding_families(self):
        for path in ('requirements-display.txt', 'requirements-tracing.txt'):
            with self.subTest(path=path):
                self.assertEqual(ci.select_checks([path], self.families),
                                 {'full': False, 'families': [], 'gallery': False, 'tests': True})

    def test_gallery_edits_do_not_rebuild_unaffected_fonts(self):
        for path in ('site/shared.css', 'icons/example.html', 'catalog.json'):
            with self.subTest(path=path):
                plan = ci.select_checks([path], self.families)
                self.assertEqual(plan['families'], [])
                self.assertTrue(plan['gallery'])

    def test_family_metadata_and_font_changes_also_check_gallery(self):
        for name in ('font.json', 'fonts/font.otf', 'svg/icon.svg', 'downloads/bundles.json'):
            with self.subTest(name=name):
                plan = ci.select_checks(['collection/first-1880/' + name], self.families)
                self.assertEqual(plan['families'], ['first-1880'])
                self.assertTrue(plan['gallery'])

    def test_deleted_and_renamed_families_check_gallery(self):
        plan = ci.select_checks(['collection/removed-1880/font.json',
                                 'collection/second-1890/font.json'], self.families)
        self.assertEqual(plan['families'], ['second-1890'])
        self.assertTrue(plan['gallery'])

    def test_docs_and_editor_pins_need_no_collection_rebuild(self):
        plan = ci.select_checks(['README.md', 'docs/WORKFLOW.md', 'site/editor-release.json'], self.families)
        self.assertEqual(plan, {'full': False, 'families': [], 'gallery': False, 'tests': False})
        plan = ci.select_checks(['tests/test_site.py', 'scripts/build_site.py'], self.families)
        self.assertEqual(plan, {'full': False, 'families': [], 'gallery': False, 'tests': True})

    def test_missing_successful_baseline_falls_back_to_full_audit(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for family in self.families:
                path = root / 'collection' / family
                path.mkdir(parents=True)
                (path / 'font.json').write_text('{}')
            with mock.patch.object(ci.subprocess, 'check_output', return_value='a' * 40):
                self.assertTrue(ci.plan(root)['full'])
            with mock.patch.object(ci.subprocess, 'check_output', side_effect=[
                subprocess.CalledProcessError(128, 'git'), 'a' * 40]):
                self.assertTrue(ci.plan(root, 'b' * 40)['full'])

    def test_uses_successful_baseline_including_changes_from_failed_pushes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            family = root / 'collection/first-1880'
            family.mkdir(parents=True)
            (family / 'font.json').write_text('{}')
            with mock.patch.object(ci.subprocess, 'check_output', side_effect=[
                b'collection/first-1880/source/glyphs/A.json\0README.md\0', 'a' * 40]) as git:
                plan = ci.plan(root, 'b' * 40)
            self.assertEqual(git.call_args_list[0].args[0][-2:], ['b' * 40, 'HEAD'])
            self.assertEqual(plan['families'], ['first-1880'])


    def test_shards_cover_the_selected_families_once_and_bound_the_checkouts(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for family, count in [('large', 400), ('small-1', 38), ('small-2', 38)]:
                package = root / 'collection' / family
                package.mkdir(parents=True)
                (package / 'font.json').write_text(ci.json.dumps({'icons': [None] * count}))
            shards = ci.package_shards(root, ['small-2', 'large', 'small-1'], limit=2)['include']
            self.assertEqual(shards[0]['families'], ['large'])
            self.assertEqual(shards[1]['families'], ['small-1', 'small-2'])
            self.assertEqual(shards[1]['paths'], '/collection/small-1/\n/collection/small-2/')
            self.assertEqual(ci.package_shards(root, []), {'include': []})

    def test_sparse_gallery_compares_blob_bytes_and_requires_committed_source(self):
        import hashlib
        import sys
        from types import SimpleNamespace
        root = Path('/example')
        content = b'<article>Foundry</article>'
        oid = hashlib.sha1(b'blob ' + str(len(content)).encode() + b'\0' + content).hexdigest().encode()
        source = 'collection/example/reference/plate.jp2'
        def outputs(*, source_exists):
            self.assertTrue(source_exists(root / source))
            self.assertFalse(source_exists(root / 'collection/example/reference/absent.jp2'))
            yield 'icons/sample.html', content
        renderer = SimpleNamespace(iter_catalog_outputs=outputs, output_bytes=lambda value: value)
        entries = b'100644 blob ' + oid + b'\ticons/sample.html\0' + b'100644 blob ' + b'6' * 40 + b'\t' + source.encode() + b'\0'
        with mock.patch.dict(sys.modules, {'fontrevival': renderer}):
            with mock.patch.object(ci.subprocess, 'check_output', return_value=entries):
                ci.committed_gallery(root)
            with mock.patch.object(ci.subprocess, 'check_output', return_value=entries.replace(oid, b'0' * 40)):
                with self.assertRaisesRegex(ValueError, 'differs'):
                    ci.committed_gallery(root)

    def test_sparse_icon_crops_use_committed_references_and_local_checks_still_measure_them(self):
        from PIL import Image

        spec = importlib.util.spec_from_file_location('sparse_gallery_fontrevival', ci.ROOT / 'scripts/fontrevival.py')
        revival = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(revival)
        with tempfile.TemporaryDirectory() as temp:
            family = Path(temp) / 'cuts'
            (family / 'source').mkdir(parents=True)
            (family / 'reference').mkdir()
            (family / 'CHANGELOG.md').write_text('# Changes\n')
            historical = 'reference/plate.png'
            crop = 'reference/registered.png'
            source = {'title': 'Original plate', 'url': 'https://example.org/source',
                      'rights': 'Public domain', 'rights_url': 'https://example.org/rights',
                      'file': historical}
            icon = {'id': 'cut', 'codepoint': 'E000', 'glyph': 'uniE000', 'name': 'Cut',
                    'specimen_number': '1', 'printed_page': 2, 'pdf_page': 3,
                    'recommended_min_px': 16, 'source_index': 0, 'tags': []}
            revival.write_json(family / 'font.json',
                               dict(schema_version=1, id='cuts', kind='icons', name='Cuts',
                                    style='Regular', version='1.000', description='One cut',
                                    designer='Uncredited', foundry='Example', sample_text='\ue000',
                                    license=revival.FONT_LICENSE, copyright=revival.COPYRIGHT_NOTICE,
                                    year=1880, postscript_name='Cuts-Regular', sources=[source],
                                    icons=[icon], observed='One cut', reconstructed='None'))
            recipe = {'glyphs': {'\ue000': {'file': crop, 'box': [0, 0, 10, 10]}}}
            revival.write_json(family / 'source/tracing.json', recipe)
            committed = {family / historical, family / crop}
            self.assertEqual(revival.metadata(family, source_exists=committed.__contains__)['icons'], [icon])
            with self.assertRaisesRegex(ValueError, 'Icon crop must use a local reference'):
                revival.metadata(family, source_exists={family / historical}.__contains__)
            recipe['glyphs']['\ue000']['box'] = [-1, 0, 10, 10]
            revival.write_json(family / 'source/tracing.json', recipe)
            with self.assertRaisesRegex(ValueError, 'Icon crop lies outside'):
                revival.metadata(family, source_exists=committed.__contains__)
            recipe['glyphs']['\ue000']['box'] = [0, 0, 10, 10]
            revival.write_json(family / 'source/tracing.json', recipe)
            Image.new('L', (10, 10)).save(family / historical)
            Image.new('L', (5, 5)).save(family / crop)
            with self.assertRaisesRegex(ValueError, 'Icon crop lies outside'):
                revival.metadata(family)
