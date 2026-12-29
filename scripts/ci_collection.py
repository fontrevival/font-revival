#!/usr/bin/env python3
"""Plan collection verification against the last successful CI commit."""
import argparse
import hashlib
import json
from math import ceil
import os
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def select_checks(changed, available, full=False):
    changed, available = set(changed), set(available)
    full = full or any(
        path in ('LICENSE', 'OFL.txt', 'FONT-LICENSES.txt', 'requirements.txt', '.python-version',
                 '.github/workflows/check.yml', 'tests/test_tracing.py')
        or path.startswith('scripts/') and path != 'scripts/build_site.py'
        for path in changed)
    touched = {path.split('/')[1] for path in changed
               if path.startswith('collection/') and len(path.split('/')) > 2}
    selected = available if full else touched & available
    gallery = full or bool(touched - available) or any(
        path in ('catalog.json', 'icons.json', 'index.html', 'icons.html')
        or path.startswith(('site/', 'icons/')) and path != 'site/editor-release.json'
        or path.startswith('collection/') and (
            path.split('/', 2)[-1] in ('font.json', 'icons.json')
            or len(path.split('/')) > 3 and path.split('/')[2] in ('fonts', 'web', 'svg', 'downloads'))
        for path in changed)
    tests = full or bool(touched) or gallery or any(
        path in ('requirements-display.txt', 'requirements-tracing.txt')
        or path.startswith(('tests/', 'scripts/')) for path in changed)
    return {'full': full, 'families': sorted(selected), 'gallery': gallery, 'tests': tests}


def plan(root, base='', full=False):
    available = [path.parent.name for path in (root / 'collection').glob('*/font.json')]
    changed = []
    # A missing or unavailable successful baseline requires a complete audit.
    if not re.fullmatch(r'[0-9a-f]{40,64}', base):
        full = True
    else:
        try:
            changed = subprocess.check_output(
                ['git', 'diff', '--no-renames', '--name-only', '-z', base, 'HEAD'], cwd=root
            ).decode().rstrip('\0').split('\0')
        except subprocess.CalledProcessError:
            full = True
    result = select_checks(changed, available, full)
    result['commit'] = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=root, text=True).strip()
    result['base'] = base
    return result


def package_shards(root, selected, limit=32):
    """Place large icon plates first so the full audit fits the runner time limit."""
    costs = {}
    for family in selected:
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', family):
            raise ValueError(f'Invalid family ID {family!r}')
        metadata = json.loads((root / 'collection' / family / 'font.json').read_text())
        costs[family] = 8 + len(metadata.get('icons', []))
    count = min(limit, len(costs), ceil(sum(costs.values()) / 150))
    groups = [[] for _ in range(count)]
    loads = [0] * count
    for family in sorted(costs, key=lambda f: (-costs[f], f)):
        slot = min(range(count), key=loads.__getitem__)
        groups[slot].append(family)
        loads[slot] += costs[family]
    return {'include': [
        {'number': i + 1, 'families': sorted(group),
         'paths': '\n'.join('/collection/' + family + '/' for family in sorted(group))}
        for i, group in enumerate(groups)
    ]}


def run_checks(selection):
    import fontrevival
    if selection['families']:
        # package() verifies the selected families once before writing archives.
        fontrevival.package(selection['families'], check_catalog=selection['gallery'])
    elif selection['gallery']:
        fontrevival.check([], check_catalog=True)


def committed_gallery(root):
    """Compare generated gallery bytes with Git blobs without checking out the previews or source scans."""
    import fontrevival

    entries = subprocess.check_output(['git', 'ls-tree', '-rz', 'HEAD'], cwd=root)
    files = {}
    for record in entries.split(b'\0'):
        if record:
            info, name = record.split(b'\t', 1)
            mode, kind, oid = info.split()
            if kind == b'blob' and mode in (b'100644', b'100755'):
                files[Path(os.fsdecode(name))] = oid.decode()
    generated = set()
    for name, content in fontrevival.iter_catalog_outputs(
            source_exists=lambda file: file.relative_to(root) in files):
        output = Path(name)
        expected = files.get(output)
        if not expected:
            raise ValueError(f'{output} is missing from the commit.')
        data = fontrevival.output_bytes(content)
        algorithm = hashlib.sha256 if len(expected) == 64 else hashlib.sha1
        actual = algorithm(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
        if actual != expected:
            raise ValueError(f'{output} differs from the generated gallery.')
        generated.add(output)
    stale = {p for p in files if p.parent == Path('icons') and p.suffix == '.html'
             or p.parent == Path('site/icon-fonts') and p.suffix == '.woff2'} - generated
    if stale:
        raise ValueError(f'Stale gallery outputs: {sorted(stale)[:12]}')
    print(f'Verified {len(generated)} committed gallery files.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    create = commands.add_parser('plan')
    create.add_argument('--base', default='')
    create.add_argument('--full', action='store_true')
    create.add_argument('--output', type=Path, required=True)
    run = commands.add_parser('run')
    run.add_argument('plan', type=Path)
    commands.add_parser('gallery')
    batch = commands.add_parser('shard')
    batch.add_argument('--families', required=True, help='JSON list from the commit validation plan')
    args = parser.parse_args()
    if args.command == 'plan':
        selection = plan(ROOT, args.base, args.full or os.environ.get('GITHUB_EVENT_NAME') == 'workflow_dispatch')
        args.output.write_text(json.dumps(selection, indent=2) + '\n')
        print(json.dumps(selection, indent=2))
        if os.environ.get('GITHUB_OUTPUT'):
            with open(os.environ['GITHUB_OUTPUT'], 'a') as output:
                matrix = package_shards(ROOT, selection['families'])
                print('matrix=' + json.dumps(matrix, separators=(',', ':')), file=output)
                print('gallery=' + str(selection['gallery']).lower(), file=output)
                for key, value in {'tests': selection['tests'],
                                   'validate': bool(selection['families']) or selection['gallery'],
                                   'packages': bool(selection['families'])}.items():
                    print(f'{key}={str(value).lower()}', file=output)
    elif args.command == 'gallery':
        committed_gallery(ROOT)
    elif args.command == 'shard':
        selected = json.loads(args.families)
        if not isinstance(selected, list) or not selected:
            raise ValueError('A package shard needs a nonempty family list.')
        run_checks({'families': selected, 'gallery': False})
    else:
        selection = json.loads(args.plan.read_text())
        head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
        if selection['commit'] != head:
            raise ValueError('The validation plan belongs to a different commit.')
        run_checks(selection)


if __name__ == '__main__':
    main()
