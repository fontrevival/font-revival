import importlib.util
import base64
import gzip
import json
import os
from pathlib import Path
import tempfile
import re
import subprocess
import unittest
from unittest import mock

SPEC = importlib.util.spec_from_file_location('build_site', Path(__file__).resolve().parents[1] / 'scripts/build_site.py')
site = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(site)
LICENSE_FIXTURE = {'LICENSE': 'MIT', 'OFL.txt': 'OFL', 'FONT-LICENSES.txt': 'MIT OR OFL-1.1'}


class PublicSiteTests(unittest.TestCase):
    def test_license_notices_are_published_and_refresh_cached_site(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / 'repo'; root.mkdir()
            cache = Path(temp) / 'cache'
            for name, content in {'index.html': '', 'icons.html': '', 'catalog.json': '{}',
                                  'icons.json': '{}', **LICENSE_FIXTURE}.items():
                (root / name).write_text(content)
            output = Path(temp) / 'published'
            site.assemble(root, output, cache=cache)
            for name, content in LICENSE_FIXTURE.items():
                self.assertEqual((output / name).read_text(), content)
            (root / 'OFL.txt').write_text('Updated OFL header')
            site.assemble(root, output, cache=cache)
            self.assertEqual((output / 'OFL.txt').read_text(), 'Updated OFL header')
            (root / 'FONT-LICENSES.txt').unlink()
            with self.assertRaises((FileNotFoundError, ValueError)):
                site.assemble(root, Path(temp) / 'incomplete', cache=cache)

    def test_staged_cache_reuses_pages_and_refreshes_changed_dependencies(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / 'repo'; root.mkdir()
            cache = Path(temp) / 'cache'
            files = {'index.html': '<img src="image.svg"><a download href="proof.pdf">Proof</a>',
                     'icons.html': '', 'catalog.json': '{}', 'icons.json': '{}', **LICENSE_FIXTURE,
                     'image.svg': '<svg>first</svg>', 'proof.pdf': 'old proof'}
            for name, content in files.items():
                (root / name).write_text(content)
            cold = Path(temp) / 'cold'
            site.assemble(root, cold, cache=cache)
            before = (cache / 'candidate.json').read_bytes()
            (root / 'proof.pdf').write_text('new externally hosted proof')
            with mock.patch.object(site, 'stage_file', side_effect=AssertionError('Unchanged page rebuilt')):
                site.assemble(root, Path(temp) / 'warm', cache=cache)
            self.assertEqual(before, (cache / 'candidate.json').read_bytes())
            (root / 'image.svg').write_text('<svg>changed</svg>')
            with mock.patch.object(site, 'stage_file', wraps=site.stage_file) as stage:
                site.assemble(root, Path(temp) / 'changed', cache=cache)
            self.assertEqual([call.args[2].name for call in stage.call_args_list], ['image.svg'])
            self.assertEqual((Path(temp) / 'changed/image.svg').read_text(), '<svg>changed</svg>')
            self.assertNotEqual(before, (cache / 'candidate.json').read_bytes())
            (root / 'proof.pdf').unlink()
            with self.assertRaisesRegex(ValueError, 'Missing gallery asset'):
                site.assemble(root, Path(temp) / 'missing', cache=cache)

    def test_staged_cache_tracks_configuration_and_repairs_corrupt_entries(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / 'repo'; root.mkdir()
            cache = Path(temp) / 'cache'
            for name, content in {'index.html': '<a download href="proof.pdf">Proof</a>',
                                  'icons.html': '', 'catalog.json': '{}', 'icons.json': '{}',
                                  **LICENSE_FIXTURE, 'proof.pdf': 'proof'}.items():
                (root / name).write_text(content)
            site.assemble(root, Path(temp) / 'first', cache=cache)
            for entry in (cache / 'staged').glob('*.bin'):
                entry.write_bytes(b'corrupt')
            repaired = Path(temp) / 'repaired'
            site.assemble(root, repaired, cache=cache)
            self.assertEqual((repaired / 'index.html').read_bytes(), (Path(temp) / 'first/index.html').read_bytes())
            changed = Path(temp) / 'changed'
            site.assemble(root, changed, download_base='https://example.test/new/', cache=cache)
            self.assertIn('https://example.test/new/proof.pdf', (changed / 'index.html').read_text())

    def test_warm_sparse_cache_does_not_fetch_unchanged_pages(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / 'repo'; root.mkdir()
            files = {'index.html': '<a href="pages/detail.html">Detail</a>', 'icons.html': '',
                     'catalog.json': '{}', 'icons.json': '{}', **LICENSE_FIXTURE,
                     'pages/detail.html': '<img src="image.svg">', 'pages/image.svg': '<svg/>'}
            for name, content in files.items():
                path = root / name; path.parent.mkdir(parents=True, exist_ok=True); path.write_text(content)
            def git(*args):
                return subprocess.run(['git', *args], cwd=root, check=True, capture_output=True)
            git('init', '--quiet'); git('add', '.')
            git('-c', 'user.name=Test', '-c', 'user.email=test@example.test',
                '-c', 'commit.gpgsign=false', 'commit', '-qm', 'Fixture')
            cache = Path(temp) / 'cache'
            site.assemble(root, Path(temp) / 'cold', cache=cache, git_source=True)
            git('sparse-checkout', 'set', '--no-cone', '/*', '!/*/')
            self.assertFalse((root / 'pages/detail.html').exists())
            with mock.patch.object(site, 'materialize', side_effect=AssertionError('Unchanged blob fetched')):
                site.assemble(root, Path(temp) / 'warm', cache=cache, git_source=True)
            self.assertEqual((Path(temp) / 'warm/pages/detail.html').read_text(), files['pages/detail.html'])
            self.assertFalse((root / 'pages/detail.html').exists())

    def test_private_editor_distribution_includes_callback_and_not_source(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / 'repository'; root.mkdir()
            files = {'index.html': '<iframe src="editor/index.html?embed=1"></iframe>',
                     'icons.html': '', 'catalog.json': '{}', 'icons.json': '{}', **LICENSE_FIXTURE,
                     'editor/index.html': '<script src="app.js"></script><link href="app.css">',
                     **{f'editor/{name}': name for name in
                        ('app.js', 'app.css', 'oauth.html', 'privacy.html', 'agents.html',
                         'document-schema.json', 'agent-tools.json', 'LICENSE.txt', 'THIRD-PARTY.txt')},
                     'editor/app.js.map': 'private source map',
                     '.editor-source/src/app.js': 'private source'}
            for name, content in files.items():
                p = root / name; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(content)
            output = Path(temp) / 'published'
            site.assemble(root, output)
            for name in ('oauth.html', 'privacy.html', 'agents.html', 'document-schema.json',
                         'agent-tools.json', 'LICENSE.txt', 'THIRD-PARTY.txt'):
                self.assertTrue((output / 'editor' / name).is_file())
            self.assertFalse((output / 'editor/app.js.map').exists())
            self.assertFalse((output / '.editor-source').exists())
            (root / 'editor/oauth.html').unlink()
            with self.assertRaisesRegex(ValueError, 'Missing editor distribution file'):
                site.assemble(root, Path(temp) / 'incomplete')

    def test_partial_clone_fetches_inline_assets_in_one_batch(self):
        with tempfile.TemporaryDirectory() as temp:
            origin = Path(temp) / 'origin'; origin.mkdir()
            names = [f'art/image-{i}.svg' for i in range(12)] + ['art/[old] image.svg']
            files = {'index.html': ''.join(f'<img src="{name}">' for name in names),
                     'icons.html': '', 'catalog.json': '{}', 'icons.json': '{}', **LICENSE_FIXTURE,
                     'archive/proof.pdf': 'large archive',
                     **{name: f'<svg>{name}</svg>' for name in names}}
            for name, content in files.items():
                p = origin / name; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(content)
            def git(root, *args, **kwargs):
                return subprocess.run(['git', *args], cwd=root, check=True,
                                      stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)
            git(origin, 'init', '--quiet')
            git(origin, 'add', '.')
            git(origin, '-c', 'user.name=Site test', '-c', 'user.email=site@example.test',
                '-c', 'commit.gpgsign=false', 'commit', '--quiet', '-m', 'Fixture')
            git(origin, 'config', 'uploadpack.allowFilter', 'true')
            git(origin, 'config', 'uploadpack.allowAnySHA1InWant', 'true')
            clone = Path(temp) / 'clone'
            git(origin, 'clone', '--quiet', '--filter=blob:none', '--no-checkout', origin.as_uri(), str(clone))
            git(clone, 'sparse-checkout', 'set', '--no-cone', '--stdin', input=b'/*\n!/*/\n')
            git(clone, 'checkout', '--quiet')
            trace = Path(temp) / 'trace.jsonl'
            with mock.patch.dict(os.environ, {'GIT_TRACE2_EVENT': str(trace)}):
                site.assemble(clone, Path(temp) / 'published', git_source=True)
            events = [json.loads(line) for line in trace.read_text().splitlines()]
            fetches = [e for e in events if e.get('event') == 'child_start' and 'fetch' in e.get('argv', [])]
            self.assertEqual(len(fetches), 1, fetches)
            for name in names:
                self.assertEqual((Path(temp) / 'published' / name).read_text(), files[name])
            self.assertFalse((clone / 'archive/proof.pdf').exists())

    def test_cached_artwork_reuses_only_matching_inputs(self):
        artwork = '<path d="' + 'M0 0H10V10Z' * 10000 + '"/>'
        page = ('<body><svg data-icon-format="monochrome" viewBox="0 0 10 10">' +
                artwork + '</svg><a download href="../collection/cuts/svg/a.svg">SVG</a></body>')
        with tempfile.TemporaryDirectory() as temp:
            cache = Path(temp)
            packed = site.cached_artwork(page, '../site/unpack-art.js', cache)
            with mock.patch.object(site, 'pack_detail_artwork', side_effect=AssertionError('cache miss')):
                self.assertEqual(site.cached_artwork(page, '../site/unpack-art.js', cache), packed)
            for changed, helper in ((page.replace('H10', 'H11'), '../site/unpack-art.js'),
                                    (page, '../../site/unpack-art.js')):
                with mock.patch.object(site, 'pack_detail_artwork', wraps=site.pack_detail_artwork) as pack:
                    result = site.cached_artwork(changed, helper, cache)
                    pack.assert_called_once()
                    self.assertNotEqual(result, packed)
            with mock.patch.object(site, 'PACKING_VERSION', 'new assembler'):
                with mock.patch.object(site, 'pack_detail_artwork', wraps=site.pack_detail_artwork) as pack:
                    self.assertEqual(site.cached_artwork(page, '../site/unpack-art.js', cache), packed)
                    pack.assert_called_once()

    def test_cached_pages_still_validate_downloads(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / 'repository'; root.mkdir()
            cache = Path(temp) / 'cache'
            artwork = '<path d="' + 'M0 0H10V10Z' * 10000 + '"/>'
            page = ('<body><svg data-icon-format="monochrome" viewBox="0 0 10 10">' +
                    artwork + '</svg><a download href="collection/cuts/svg/a.svg">SVG</a></body>')
            files = {'index.html': page, 'icons.html': '', 'catalog.json': '{}',
                     'icons.json': '{}', **LICENSE_FIXTURE, 'site/unpack-art.js': 'unpack',
                     'collection/cuts/svg/a.svg': '<svg/>'}
            for name, content in files.items():
                p = root / name; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(content)
            site.assemble(root, Path(temp) / 'cold', cache=cache)
            site.assemble(root, Path(temp) / 'warm', cache=cache)
            self.assertEqual((Path(temp) / 'cold/index.html').read_bytes(),
                             (Path(temp) / 'warm/index.html').read_bytes())
            (root / 'collection/cuts/svg/a.svg').unlink()
            with self.assertRaisesRegex(ValueError, 'Missing gallery asset'):
                site.assemble(root, Path(temp) / 'missing', cache=cache)

    def test_sparse_assembly_fetches_transitive_inline_assets_and_validates_downloads(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / 'repository'; root.mkdir()
            files = {
                'index.html': '<a href="icons/detail.html">Detail</a>',
                'icons.html': '', 'catalog.json': '{}', 'icons.json': '{}', **LICENSE_FIXTURE,
                'icons/detail.html': '<link href="../site/font.css"><a download href="../archive/proof.pdf">Proof</a>',
                'site/font.css': '@font-face{src:url(../collection/face/web/font.woff2)}',
                'collection/face/web/font.woff2': 'font', 'archive/proof.pdf': 'large proof',
                'archive/source.ttx': 'large master',
            }
            for name, content in files.items():
                p = root / name; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(content)
            full = Path(temp) / 'full'
            site.assemble(root, full)
            def git(*args, **kwargs):
                return subprocess.run(['git', *args], cwd=root, check=True,
                                      stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)
            git('init', '--quiet')
            git('add', '.')
            git('-c', 'user.name=Site test', '-c', 'user.email=site@example.test',
                '-c', 'commit.gpgsign=false', 'commit', '--quiet', '-m', 'Fixture')
            git('sparse-checkout', 'set', '--no-cone', '--stdin', input=b'/*\n!/*/\n')
            self.assertFalse((root / 'icons/detail.html').exists())
            sparse = Path(temp) / 'sparse'
            site.assemble(root, sparse, git_source=True)
            expected = {p.relative_to(full): p.read_bytes() for p in full.rglob('*') if p.is_file()}
            actual = {p.relative_to(sparse): p.read_bytes() for p in sparse.rglob('*') if p.is_file()}
            self.assertEqual(actual, expected)
            self.assertTrue((root / 'collection/face/web/font.woff2').is_file())
            self.assertFalse((root / 'archive/proof.pdf').exists())
            self.assertFalse((root / 'archive/source.ttx').exists())
            (root / 'index.html').write_text('<a download href="archive/missing.pdf">Missing</a>')
            with self.assertRaisesRegex(ValueError, 'Missing gallery asset'):
                site.assemble(root, Path(temp) / 'missing', git_source=True)

    def test_social_images_are_published_from_absolute_metadata_urls(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / 'repository'; root.mkdir()
            output = Path(temp) / 'published'
            image_url = site.SITE_BASE + 'site/preview.png'
            files = {
                'index.html': f'<meta property="og:image" content="{image_url}">',
                'icons.html': f'<meta name="twitter:image" content="{image_url}">',
                'site/preview.png': 'preview',
                'catalog.json': '{}', 'icons.json': '{}', **LICENSE_FIXTURE,
            }
            for name, content in files.items():
                file = root / name; file.parent.mkdir(parents=True, exist_ok=True); file.write_text(content)
            site.assemble(root, output)
            self.assertEqual((output / 'site/preview.png').read_text(), 'preview')
            for page in ('index.html', 'icons.html'):
                self.assertEqual((output / page).read_text(), files[page])
            self.assertIsNone(site.local_path(root, root / 'index.html', 'https://example.test/preview.png'))
            (root / 'site/preview.png').unlink()
            with self.assertRaisesRegex(ValueError, 'Missing gallery asset'):
                site.assemble(root, output)

    def test_published_artwork_round_trips_without_changing_paths_or_accessibility(self):
        artwork = '<path class="fr-primary" transform="scale(1 -1)" d="' + 'M0 0L123.015625 456.984375Z' * 12000 + '"/>'
        original = ('<body><svg data-icon-format="multitone" aria-label="Historical &amp; new" '
                    'viewBox="0 -1900 2048 2048">' + artwork + '</svg>'
                    '<a download href="../collection/cuts/svg/multitone/example.svg">SVG</a></body>')
        packed = site.pack_detail_artwork(original, '../site/unpack-art.js')
        payload = re.search(r'data-packed-svg>([^<]+)</script>', packed).group(1)
        self.assertIn('data-packed-encoding="base85"', packed)
        self.assertNotRegex(payload, r'[<>&]')
        self.assertEqual(gzip.decompress(base64.b85decode(payload.translate(str.maketrans('[].', '<>&')))).decode(), artwork)
        self.assertLess(len(packed), len(original) // 2)
        self.assertIn('aria-label="Historical &amp; new"', packed)
        self.assertIn('x="0" y="-1900" width="2048" height="2048"', packed)
        self.assertEqual(packed.count('src="../site/unpack-art.js"'), 1)
        self.assertEqual(packed, site.pack_detail_artwork(original, '../site/unpack-art.js'))

    def test_dense_previews_use_their_downloadable_geometry_and_keep_layer_styles(self):
        artwork = ('<path class="fr-primary" transform="scale(1,-1)" d="M0 0H5Z"/>\n'
                   '<path class="fr-secondary" fill-opacity=".55" d="M2 3H6Z"/>')
        url = '../collection/test/svg/multitone/cut.svg'
        page = (f'<body><svg data-icon-format="multitone" viewBox="0 -900 800 1000">{artwork}</svg>'
                f'<a download href="{url}">SVG</a></body>')
        with mock.patch.object(site, 'EXTERNAL_SVG_MINIMUM', 1):
            published = site.pack_detail_artwork(page, '../site/unpack-art.js', minimum=0)
        self.assertIn(f'data-source-svg="{url}" href="{url}"', published)
        self.assertIn('x="0" y="-900" width="800" height="1000"', published)
        self.assertIn('<path class="fr-primary" transform="scale(1,-1)"/>', published)
        self.assertIn('<path class="fr-secondary" fill-opacity=".55"/>', published)
        self.assertNotIn('M0 0H5Z', published)
        self.assertEqual(published.count('src="../site/unpack-art.js"'), 1)

    def test_small_or_unlinked_artwork_stays_inline(self):
        original = '<body><svg data-icon-format="monochrome" viewBox="0 0 10 10"><path d="M0 0H10V10Z"/></svg></body>'
        self.assertEqual(site.pack_detail_artwork(original, 'loader.js'), original)
        self.assertEqual(site.pack_detail_artwork(original, 'loader.js', minimum=0), original)

    def test_public_assembly_copies_unpacker_and_routes_fallback_to_download(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / 'repository'; root.mkdir()
            output = Path(temp) / 'published'
            artwork = '<path d="' + 'M0 0H10V10Z' * 2000 + '"/>'
            page = ('<body><svg data-icon-format="monochrome" viewBox="0 -1900 2048 2048">' + artwork +
                    '</svg><a download href="../collection/cuts/svg/example.svg">SVG</a>'
                    '<script type="application/octet-stream" data-packed-svg>url(encoded-bytes)</script></body>')
            files = {'index.html': '<a href="icons.html">Icons</a>',
                     'icons.html': '<a href="icons/example.html">Example</a>',
                     'icons/example.html': page, 'site/unpack-art.js': 'unpack',
                     'collection/cuts/svg/example.svg': '<svg/>',
                     'catalog.json': '{}', 'icons.json': '{}', **LICENSE_FIXTURE}
            for name, content in files.items():
                file = root / name; file.parent.mkdir(parents=True, exist_ok=True); file.write_text(content)
            site.assemble(root, output, 'https://example.test/repository/')
            self.assertEqual((root / 'icons/example.html').read_text(), page)
            self.assertEqual((output / 'site/unpack-art.js').read_text(), 'unpack')
            public = (output / 'icons/example.html').read_text()
            self.assertIn('<image data-fallback-href="https://example.test/repository/collection/cuts/svg/example.svg"', public)
            self.assertIn('data-packed-svg>', public)
            self.assertFalse((output / 'collection/cuts/svg/example.svg').exists())

    def test_detail_styles_are_shared_with_relative_dependencies_and_cached_pages(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / 'repository'
            output = Path(temp) / 'published'
            restored = Path(temp) / 'restored'
            cache = Path(temp) / 'cache'
            css = '\n.icon{background:url("../site/decor.svg")}' + '\n.icon{color:#202020}' * 240
            page = '<head><style>' + css + '</style></head><body><svg aria-label="Design"/></body>'
            files = {'index.html': '<a href="icons.html">Icons</a>',
                     'icons.html': '<a href="icons/one.html">One</a><a href="icons/two.html">Two</a>',
                     'icons/one.html': page, 'icons/two.html': page.replace('Design', 'Another design'),
                     'site/decor.svg': '<svg/>', 'catalog.json': '{}', 'icons.json': '{}', **LICENSE_FIXTURE}
            for name, content in files.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content)
            first = site.assemble(root, output, cache=cache)
            second = site.assemble(root, restored, cache=cache)
            self.assertEqual(first, second)
            for destination in (output, restored):
                styles = list((destination / 'icons').glob('_detail-*.css'))
                self.assertEqual(len(styles), 1)
                self.assertEqual(styles[0].read_text(), css)
                self.assertEqual((destination / 'site/decor.svg').read_text(), '<svg/>')
                for name in ('one', 'two'):
                    html = (destination / 'icons' / (name + '.html')).read_text()
                    self.assertIn('<link rel="stylesheet" href="' + styles[0].name + '">', html)
                    self.assertNotIn('<style>', html)
            self.assertEqual((root / 'icons/one.html').read_text(), page)

    def test_document_fragment_style_stays_inline(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            page = root / 'icons' / 'example.html'
            page.parent.mkdir()
            html = '<head><style>.icon{filter:url(#wash)}' + '.other{color:black}' * 220 + '</style></head>'
            page.write_text(html)
            self.assertEqual(site.share_detail_styles(root, {Path('icons/example.html')}), set())
            self.assertEqual(page.read_text(), html)

    def test_download_artwork_and_comparison_images_do_not_duplicate_the_gallery(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / 'repository'; root.mkdir()
            output = Path(temp) / 'published'
            files = {'index.html': '<a href="icons.html">Icons</a>',
                     'icons.html': '<svg><path d="M0 0H10V10Z"/></svg><a download href="art.svg">SVG</a><img class="comparison" src="comparison.png"><a download href="thumb.png">PNG</a><img src="thumb.png">',
                     'catalog.json': '{}', 'icons.json': '{}', **LICENSE_FIXTURE,
                     'art.svg': '<svg/>', 'comparison.png': 'large proof', 'thumb.png': 'thumbnail'}
            for name, content in files.items():
                (root / name).write_text(content)
            site.assemble(root, output, 'https://example.test/repository/')
            public = (output / 'icons.html').read_text()
            self.assertIn('href="https://example.test/repository/art.svg"', public)
            self.assertIn('src="https://example.test/repository/comparison.png"', public)
            self.assertIn('src="thumb.png"', public)
            self.assertTrue((output / 'thumb.png').is_file())
            self.assertFalse((output / 'art.svg').exists())
            self.assertFalse((output / 'comparison.png').exists())
            self.assertEqual(files['icons.html'], (root / 'icons.html').read_text())

    def test_local_gallery_and_downloads_survive_public_assembly(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / 'repository'; root.mkdir()
            output = Path(temp) / 'published'
            files = {
                'index.html': '<a href="icons.html">Icons</a>',
                'icons.html': '<link href="web/icons.css"><article data-art-chunk="art/1.js"><img src="proof.png"><a href="proof.pdf#page=2">Proof</a><a download href="bundle.zip">Download</a></article>',
                'catalog.json': '{}', 'icons.json': '{}', **LICENSE_FIXTURE,
                'web/icons.css': '@import url("font.css");',
                'web/font.css': '@font-face{src:url(../fonts/icons.woff2)}',
                'fonts/icons.woff2': 'font', 'art/1.js': 'artwork',
                'proof.png': 'preview', 'proof.pdf': 'full proof', 'bundle.zip': 'bundle',
                'source/font.ttx': 'editable master',
            }
            for name, text in files.items():
                file = root / name; file.parent.mkdir(parents=True, exist_ok=True); file.write_text(text)
            size, count = site.assemble(root, output, 'https://example.test/repository/')
            self.assertGreater(size, 0)
            self.assertEqual(count, 12)
            self.assertEqual((root / 'icons.html').read_text(), files['icons.html'])
            public = (output / 'icons.html').read_text()
            self.assertIn('https://example.test/repository/proof.pdf#page=2', public)
            self.assertIn('https://example.test/repository/bundle.zip', public)
            self.assertEqual((output / 'fonts/icons.woff2').read_text(), 'font')
            self.assertEqual((output / 'art/1.js').read_text(), 'artwork')
            self.assertFalse((output / 'source').exists())
            self.assertFalse((output / 'bundle.zip').exists())

    def test_nested_icon_pages_resolve_assets_and_filtered_return_links(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / 'repository'; root.mkdir()
            output = Path(temp) / 'published'
            files = {
                'index.html': '<a href="icons.html">Icons</a>',
                'icons.html': '<a href="icons/father-christmas.html">Father Christmas</a>',
                'icons/father-christmas.html': '<a href="../icons.html?section=holiday-cuts#collection">Holiday cuts</a><link href="../site/icon-fonts/icons.css"><script src="../site/icon-detail.js"></script><a href="../collection/cuts/downloads/web.zip">Download</a>',
                'site/icon-fonts/icons.css': '@font-face{src:url(cuts-000.woff2);unicode-range:U+E000}',
                'site/icon-fonts/cuts-000.woff2': 'subset',
                'site/icon-detail.js': 'controls',
                'collection/cuts/downloads/web.zip': 'bundle',
                'catalog.json': '{}', 'icons.json': '{}', **LICENSE_FIXTURE,
            }
            for name, text in files.items():
                file = root / name; file.parent.mkdir(parents=True, exist_ok=True); file.write_text(text)
            _, count = site.assemble(root, output, 'https://example.test/repository/')
            self.assertEqual(count, 11)
            public = (output / 'icons/father-christmas.html').read_text()
            self.assertIn('../icons.html?section=holiday-cuts#collection', public)
            self.assertIn('https://example.test/repository/collection/cuts/downloads/web.zip', public)
            self.assertEqual((output / 'site/icon-fonts/cuts-000.woff2').read_text(), 'subset')
            self.assertEqual((output / 'site/icon-detail.js').read_text(), 'controls')
            self.assertEqual((root / 'icons/father-christmas.html').read_text(), files['icons/father-christmas.html'])

    def test_missing_or_outside_assets_fail_before_deployment(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            with self.assertRaises(ValueError):
                site.local_path(root, root / 'icons.html', 'missing.svg')
            with self.assertRaises(ValueError):
                site.local_path(root, root / 'icons.html', '../outside.svg')


if __name__ == '__main__':
    unittest.main()
