"""Verify foundry attribution and published archive names."""
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from icon_foundries import archive_name, group_icon_plates, readme_foundry_index
from fontrevival import text_source_coverage


def plate(identifier, foundry, count=1):
    return {'id': identifier, 'foundry': foundry, 'icons': [{}] * count}


class IconFoundryTests(unittest.TestCase):
    def test_text_coverage_is_a_native_disclosure_with_escaped_source_metadata(self):
        metadata = {'observed': 'A–R & 1–8', 'reconstructed': 'S < T; comma inferred.'}
        coverage = text_source_coverage(metadata)
        self.assertIn('<details class="type-source-coverage"><summary>Historical source coverage</summary>', coverage)
        self.assertIn('<dd>A–R &amp; 1–8</dd>', coverage)
        self.assertIn('<dd>S &lt; T; comma inferred.</dd>', coverage)

    def test_attributed_branch_stock_and_collective_imprints(self):
        plates = [plate('american-type-founders-company-collective-central-ornaments-1896', 'American Type Founders'),
                  plate('atf-general-1896', 'American Type Founders Company, Philadelphia'),
                  plate('atf-san-francisco-1896', 'American Type Founders Company, San Francisco'),
                  plate('atf-mackellar-1896', 'MacKellar, Smiths & Jordan Foundry, American Type Founders Company', 3),
                  plate('mackellar-1878', 'MacKellar, Smiths & Jordan, Philadelphia', 5),
                  plate('pony-ornaments-1893', 'Great Western Type Foundry, Kansas City')]
        groups, owners = group_icon_plates(plates)
        self.assertEqual(group_icon_plates(reversed(plates)), (groups, owners))
        self.assertEqual(owners['american-type-founders-company-collective-central-ornaments-1896'], 'central')
        self.assertEqual(owners['atf-general-1896'], 'american-type-founders-company')
        self.assertEqual(owners['atf-san-francisco-1896'], 'american-type-founders-company-san-francisco')
        self.assertEqual(owners['pony-ornaments-1893'], 'barnhart')
        mackellar = next(g for g in groups if g['id'] == 'mackellar')
        self.assertEqual(mackellar['plates'], ['atf-mackellar-1896', 'mackellar-1878'])
        self.assertEqual(mackellar['icon_count'], 8)

    def test_release_part_links_and_readme_are_in_sync(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            site = root / 'site'
            site.mkdir()
            shutil.copyfile(ROOT / 'site/icon-foundries.json', site / 'icon-foundries.json')
            names = [archive_name('boston'), archive_name('boston', 2)]
            parts = site / 'icon-foundry-downloads.json'
            parts.write_text(json.dumps({'boston': names}))
            groups, _ = group_icon_plates([plate('boston-cuts-1832', 'Boston Type and Stereotype Foundry', 19)], root)
            download = groups[0]['downloads']
            self.assertEqual([part['name'] for part in download['parts']], names)
            self.assertTrue(download['manifest'].endswith('/boston-icons.json'))
            readme = 'Before\n<!-- foundry-collections:start -->\nOld\n<!-- foundry-collections:end -->\nAfter\n'
            new = readme_foundry_index(readme, groups)
            self.assertEqual(readme_foundry_index(new, groups), new)
            self.assertIn('19 designs across 1 foundry collection', new)
            self.assertIn('[ZIP 2](' + download['parts'][1]['url'] + ')', new)
            self.assertTrue(new.startswith('Before\n') and new.endswith('\nAfter\n'))
            parts.write_text(json.dumps({'boston': names[::-1]}))
            with self.assertRaisesRegex(ValueError, 'archive names or order'):
                group_icon_plates([plate('boston-1832', 'Boston Type Foundry')], root)
