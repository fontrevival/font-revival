"""Group icon delivery plates under their documented foundries or issuers."""
from collections import defaultdict
import json
from pathlib import Path
import re
import unicodedata


ROOT = Path(__file__).resolve().parents[1]
RELEASE_ASSETS = 'https://github.com/fontrevival/font-revival/releases/latest/download/'
SLUG = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*')
README_START = '<!-- foundry-collections:start -->'
README_END = '<!-- foundry-collections:end -->'


def normalized(name):
    return ' '.join(name.casefold().replace('’', "'").split())


def literal_id(name):
    normalized_name = unicodedata.normalize('NFKD', normalized(name))
    ascii_name = normalized_name.encode('ascii', 'ignore').decode()
    return '-'.join(re.findall(r'[a-z0-9]+', ascii_name))


def archive_name(foundry, part=1):
    number = f'-{part}' if part > 1 else ''
    return f'{foundry}-icons{number}.zip'


def download_links(foundry, recorded_parts):
    names = recorded_parts.get(foundry, [archive_name(foundry)])
    if names != [archive_name(foundry, part) for part in range(1, len(names) + 1)] or not names:
        raise ValueError(f'{foundry}: inconsistent foundry archive names or order.')
    return {'manifest': f'{RELEASE_ASSETS}{foundry}-icons.json',
            'parts': [{'name': name, 'url': RELEASE_ASSETS + name} for name in names]}


def group_icon_plates(plates, root=ROOT):
    """Return foundry summaries and a delivery-plate-to-foundry index.

    Unknown historical issuer names keep their literal documented identity. The
    explicit aliases reconcile source variants and documented ATF branch stock.
    """
    site = root / 'site'
    grouping = json.loads((site / 'icon-foundries.json').read_text())
    downloads = site / 'icon-foundry-downloads.json'
    part_names = json.loads(downloads.read_text()) if downloads.is_file() else {}
    groups = grouping['foundries']
    assert grouping['schema_version'] == 1
    assignments = {}
    for key, group in groups.items():
        if not SLUG.fullmatch(key):
            raise ValueError(f'Invalid foundry ID: {key}')
        for name in (group['name'], *group.get('aliases', [])):
            alias = normalized(name)
            if alias in assignments and assignments[alias] != key:
                raise ValueError(f'Foundry alias is assigned twice: {name}')
            assignments[alias] = key

    member_plates = defaultdict(list)
    owner_by_plate = {}
    icon_counts = defaultdict(int)
    for plate in plates:
        member = plate['id']
        name = plate['foundry']
        key = grouping.get('plates', {}).get(member) or assignments.get(normalized(name))
        if key is None:
            key = literal_id(name)
            if not key or key in groups:
                raise ValueError(f'{member}: please disambiguate foundry {name!r}.')
            groups[key] = {'name': name,
                           'description': 'Stock grouped by the documented maker or specimen issuer.'}
            assignments[normalized(name)] = key
        if key not in groups or member in owner_by_plate:
            raise ValueError(f'{member}: undefined foundry or duplicate plate membership.')
        owner_by_plate[member] = key
        member_plates[key].append(member)
        icon_counts[key] += len(plate['icons'])

    collections = []
    for key in sorted(member_plates, key=lambda key: (normalized(groups[key]['name']), key)):
        group = groups[key]
        collections.append({'id': key, 'name': group['name'], 'description': group['description'],
                            'icon_count': icon_counts[key], 'plates': sorted(member_plates[key]),
                            'downloads': download_links(key, part_names)})
    return collections, owner_by_plate


def readme_foundry_index(existing, collections):
    """Render the marked README table from the same public foundry index."""
    before, opening, rest = existing.partition(README_START)
    if not opening:
        return existing
    _, ending, after = rest.partition(README_END)
    if not ending:
        raise ValueError('README foundry table needs its closing marker.')
    rows = ['| Foundry collection | Designs | Plates | Downloads |',
            '| --- | ---: | ---: | --- |']
    for group in collections:
        link = f'https://font-revival.com/icons.html?collection={group["id"]}#collection'
        parts = group['downloads']['parts']
        downloads = [f'[ZIP{f" {number}" if len(parts) > 1 else ""}]({part["url"]})'
                     for number, part in enumerate(parts, 1)]
        downloads.append(f'[Manifest]({group["downloads"]["manifest"]})')
        rows.append(f'| [{group["name"]}]({link}) | {group["icon_count"]:,} | {len(group["plates"])} | '
                    + ' · '.join(downloads) + ' |')
    icon_count = sum(group['icon_count'] for group in collections)
    design_word = 'design' if icon_count == 1 else 'designs'
    foundry_word = 'collection' if len(collections) == 1 else 'collections'
    intro = f'**{icon_count:,} {design_word} across {len(collections)} foundry {foundry_word}.**'
    return before + opening + '\n\n' + intro + '\n\n' + '\n'.join(rows) + '\n\n' + ending + after
