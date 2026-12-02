#!/usr/bin/env python3
"""Build and verify foundry downloads from the editable icon plates in the collection."""
import argparse
import hashlib
import json
import zipfile
from pathlib import Path

from icon_foundries import archive_name, group_icon_plates

ROOT = Path(__file__).resolve().parents[1]
LICENSES = ('FONT-LICENSES.txt', 'LICENSE', 'OFL.txt')
VOLUME_LIMIT = 1400 * 1024**2
TIMESTAMP = (2026, 1, 1, 0, 0, 0)


def json_bytes(value):
    return (json.dumps(value, indent=2, ensure_ascii=False) + '\n').encode()


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def plate_files(root, plate):
    family = root / 'collection' / plate
    sums = family / 'SHA256SUMS.txt'
    for line in sums.read_text().splitlines():
        sha, relative = line.split('  ', 1)
        file = family / relative
        if len(sha) != 64 or Path(relative).is_absolute() or '..' in Path(relative).parts:
            raise ValueError(f'{sums}: invalid manifest entry {relative}')
        yield f'collection/{plate}/{relative}', file, sha
    yield f'collection/{plate}/SHA256SUMS.txt', sums, digest(sums)


def partition(root, plates, limit):
    # Use uncompressed lengths, plus overhead for the name, both ZIP headers and
    # a margin for Deflate expansion. Volumes remain ordinary independent ZIPs.
    volume, size = [], 0
    for plate in sorted(plates):
        for name, file, sha in plate_files(root, plate):
            length = file.stat().st_size
            estimate = length + length // 1000 + 2 * len(name.encode()) + 256
            if estimate > limit:
                raise ValueError(f'{name} exceeds the requested archive part size.')
            if volume and size + estimate > limit:
                yield volume
                volume, size = [], 0
            volume.append((name, file, sha))
            size += estimate
    if volume:
        yield volume


def register(root):
    plates = []
    for file in sorted((root / 'collection').glob('*/font.json')):
        data = json.loads(file.read_text())
        if data.get('kind') == 'icons':
            plates.append(data)
    return group_icon_plates(plates, root=root)[0]


def zip_info(name):
    info = zipfile.ZipInfo(name, TIMESTAMP)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o100644 << 16
    return info


def payload(group, release):
    return {key: group[key] for key in ('id', 'name', 'description', 'plates', 'icon_count')} | {
        'release': release,
        'instructions': 'Extract every numbered part into the same folder. Each plate includes fonts, artwork, editable sources, historical references and SHA256SUMS.txt.',
    }


def make_volume(destination, files, root, metadata):
    temp = destination.with_suffix('.partial')
    with zipfile.ZipFile(temp, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for name in LICENSES:
            archive.writestr(zip_info(name), (root / name).read_bytes())
        archive.writestr(zip_info('foundry.json'), json_bytes(metadata))
        for name, file, expected in files:
            check = hashlib.sha256()
            with file.open('rb') as src, archive.open(zip_info(name), 'w') as dest:
                while block := src.read(1024 * 1024):
                    check.update(block)
                    dest.write(block)
            if check.hexdigest() != expected:
                raise ValueError(f'{file} does not match the plate checksum manifest.')
    if temp.stat().st_size >= 2 * 1024**3:
        raise ValueError(f'{destination.name} exceeds the release asset limit.')
    # Reading every entry tests the central directory and each entry's CRC.
    with zipfile.ZipFile(temp) as archive:
        if problem := archive.testzip():
            raise ValueError(f'{destination.name}: invalid CRC for {problem}')
        if set(archive.namelist()) != {*LICENSES, 'foundry.json', *(name for name, _, _ in files)}:
            raise ValueError(f'{destination.name}: unexpected archive members.')
    temp.replace(destination)
    return {'name': destination.name, 'bytes': destination.stat().st_size,
            'sha256': digest(destination), 'plate_files': len(files)}


def run(args):
    root = args.root.resolve()
    plan = {}
    for group in register(root):
        key = group['id']
        if args.foundry and args.foundry != key:
            continue
        parts = list(partition(root, group['plates'], args.limit))
        names = [archive_name(key, i) for i in range(1, len(parts) + 1)]
        plan[key] = names
        if args.command == 'build':
            args.output.mkdir(parents=True, exist_ok=True)
            metadata = payload(group, args.release)
            assets = [make_volume(args.output / name, files, root, metadata)
                      for name, files in zip(names, parts, strict=True)]
            (args.output / f'{key}-icons.json').write_bytes(json_bytes(metadata | {'parts': assets}))
    if not plan:
        raise ValueError('No foundry matched the selection.')
    if args.command == 'plan':
        args.output.write_bytes(json_bytes(plan))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('plan', 'build'))
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--release', required=True)
    parser.add_argument('--foundry')
    parser.add_argument('--limit', type=int, default=VOLUME_LIMIT)
    run(parser.parse_args())
