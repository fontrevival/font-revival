#!/usr/bin/env python3
"""Assemble the public gallery; keep large downloads on the repository host.

The editable masters, native scans and full proofs remain in the repository.
Local galleries retain relative paths. Staged downloads and comparison previews
link to the same committed files on GitHub, avoiding duplicate large assets
in GitHub Pages' 1 GB published-site allowance.
"""
import argparse
import base64
import gzip
import hashlib
from html.parser import HTMLParser
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
from urllib.parse import quote, unquote, urlsplit

REPO = Path(__file__).resolve().parents[1]
SITE_BASE = 'https://font-revival.com/'
DOWNLOAD_BASE = 'https://raw.githubusercontent.com/fontrevival/font-revival/main/'
CSS_URL = re.compile(r'url\(\s*[\'"]?([^\s\)\'"]+)[\'"]?\s*\)')
DETAIL_SVG = re.compile(r'(<svg\b[^>]*\bdata-icon-format="(multitone|monochrome)"[^>]*>)(.*?)(</svg>)', re.S)
EXTERNAL_SVG_MINIMUM = 512 * 1024
PACKED_SVG_SCRIPT = re.compile(r'<script\b[^>]*\bdata-packed-svg[^>]*>.*?</script>', re.S)
DETAIL_STYLE = re.compile(rb'<style>(.*?)</style>', re.S)
PACKING_VERSION = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


def pack_detail_artwork(content, helper_url, minimum=8_192):
    """Losslessly pack large preview paths in the published HTML only.

    The ordinary SVG download is also a visible fallback. The browser restores
    the exact inline paths so the existing size and colour controls still work.
    Local repository pages and downloadable artwork stay plain SVG.
    """
    packed = False

    def replace(match):
        nonlocal packed
        opening, kind, artwork, closing = match.groups()
        art_bytes = artwork.encode()
        if len(art_bytes) < minimum:
            return match.group()
        prefix = 'multitone/' if kind == 'multitone' else ''
        download = re.search(r'<a download href="([^"]+/svg/' + prefix + r'[^/"<>]+\.svg)">', content)
        viewbox = re.search(r'viewBox="([^"]+)"', opening)
        if not download or not viewbox:
            return match.group()
        x, y, width, height = viewbox.group(1).split()
        if len(art_bytes) >= EXTERNAL_SVG_MINIMUM:
            # The font gallery and downloadable SVG use the same paths. Keep the
            # preview's presentation attributes and load only the dense geometry.
            paths = re.findall(r'<path\b[^>]*\sd="[^"]+"[^>]*/>', artwork)
            if paths and ''.join(artwork.splitlines()) == ''.join(paths):
                placeholders = ''.join(re.sub(r'\sd="[^"]+"', '', path) for path in paths)
                url = download.group(1)
                image = (f'<image data-source-svg="{url}" href="{url}" x="{x}" y="{y}" '
                         f'width="{width}" height="{height}"/>')
                packed = True
                return opening + image + placeholders + closing
        # Replace markup characters with symbols outside the Base85 alphabet.
        # This protects the payload from closing tags and SVG entity parsing.
        # Reserve the more expensive compression pass for dense artwork.
        level = 9 if len(art_bytes) >= 262_144 else 6
        payload = base64.b85encode(gzip.compress(art_bytes, compresslevel=level, mtime=0))
        payload = payload.decode('ascii').translate(str.maketrans('<>&', '[].'))
        fallback = (f'<image data-fallback-href="{download.group(1)}" x="{x}" y="{y}" '
                    f'width="{width}" height="{height}"/>')
        data = (fallback + '<script type="application/octet-stream" data-packed-encoding="base85" data-packed-svg>'
                + payload + '</script>')
        if len(data.encode()) >= len(art_bytes):
            return match.group()
        packed = True
        return opening + data + closing

    content = DETAIL_SVG.sub(replace, content)
    if packed:
        script = f'<script defer src="{html.escape(helper_url, quote=True)}"></script>\n'
        content = content.replace('</body>', script + '</body>')
    return content


def cached_artwork(content, helper_url, cache=None):
    """Reuse losslessly packed pages; invalidate on input or assembler changes."""
    if cache is None or len(content) < 100_000:
        return pack_detail_artwork(content, helper_url)
    key = hashlib.sha256('\0'.join((PACKING_VERSION, helper_url, content)).encode()).hexdigest()
    cached = cache / (key + '.html')
    if cached.is_file():
        return cached.read_text()
    packed = pack_detail_artwork(content, helper_url)
    cache.mkdir(parents=True, exist_ok=True)
    temporary = cached.with_suffix('.tmp')
    temporary.write_text(packed)
    temporary.replace(cached)
    return packed


def committed_files(root):
    """Read path metadata without fetching archival blobs in a partial clone."""
    listing = subprocess.check_output(['git', 'ls-tree', '-rz', 'HEAD'], cwd=root)
    result = {}
    for entry in listing.split(b'\0'):
        if entry:
            info, name = entry.split(b'\t', 1)
            result[Path(os.fsdecode(name))] = info.split()[2].decode()
    return result


def stage_cache_key(root, file, download_base, tracked):
    relative = file.relative_to(root)
    fingerprint = tracked.get(relative) if tracked is not None else None
    if file.is_file():
        # Match Git's blob ID, including for locally modified files. Missing
        # sparse-checkout files can use their committed ID without a download.
        data = file.read_bytes()
        algorithm = hashlib.sha256 if fingerprint and len(fingerprint) == 64 else hashlib.sha1
        fingerprint = algorithm(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
    if fingerprint is None:
        return None
    return hashlib.sha256('\0'.join((PACKING_VERSION, download_base,
                                    relative.as_posix(), fingerprint)).encode()).hexdigest()


def restore_staged(root, output, file, cache, key, tracked):
    if key is None:
        return None
    entry = cache / 'staged' / key
    try:
        record = json.loads(entry.with_suffix('.json').read_text())
        data = entry.with_suffix('.bin').read_bytes()
        if hashlib.sha256(data).hexdigest() != record['sha256']:
            return None
        references, dependencies = record['references'], record['dependencies']
    except (OSError, ValueError, KeyError):
        return None
    # Cached HTML must still reject deleted downloads and inline dependencies.
    for name in references:
        local_path(root, root / 'index.html', '/' + name, tracked)
    destination = output / file.relative_to(root)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(data)
    return [local_path(root, root / 'index.html', '/' + name, tracked) for name in dependencies]


def save_staged(root, output, file, cache, key, references, dependencies):
    if key is None:
        return
    entry = cache / 'staged' / key
    entry.parent.mkdir(parents=True, exist_ok=True)
    data = (output / file.relative_to(root)).read_bytes()
    record = {'sha256': hashlib.sha256(data).hexdigest(), 'references': sorted(references),
              'dependencies': sorted({p.relative_to(root).as_posix() for p in dependencies})}
    for suffix, content in (('.bin', data), ('.json', json.dumps(record).encode())):
        temporary = entry.with_suffix(suffix + '.tmp')
        temporary.write_bytes(content)
        temporary.replace(entry.with_suffix(suffix))


def materialize(root, files, tracked):
    """Fetch missing inline dependencies together, leaving downloads on GitHub."""
    missing = []
    for file in sorted(files):
        if file.is_file():
            continue
        relative = file.relative_to(root)
        if relative not in tracked:
            raise ValueError(f'Missing gallery asset: {relative}')
        # Non-cone sparse patterns are rooted and literal, even for names with
        # glob characters or spaces. Updating the sparse checkout uses Git's
        # bulk blob prefetch; restoring individual paths can fetch serially.
        pattern = relative.as_posix()
        for char in ('\\', '*', '?', '[', ' '):
            pattern = pattern.replace(char, '\\' + char)
        missing.append('/' + pattern)
    if missing:
        subprocess.run(['git', 'sparse-checkout', 'add', '--stdin'],
                       cwd=root, input=('\n'.join(missing) + '\n').encode(), check=True)


class References(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = set()
        self.downloads = set()
        self.comparison_images = set()
        self.inline_assets = set()

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == 'meta' and (attributes.get('property') in ('og:image', 'og:image:secure_url')
                              or attributes.get('name') == 'twitter:image'):
            if attributes.get('content'):
                self.urls.add(attributes['content'])
                self.inline_assets.add(attributes['content'])
        if tag == 'a' and 'download' in attributes and attributes.get('href'):
            self.downloads.add(attributes['href'])
        comparison = tag == 'img' and 'comparison' in attributes.get('class', '').split()
        if comparison and attributes.get('src'):
            self.comparison_images.add(attributes['src'])
        for key, value in attrs:
            if key in ('src', 'href', 'data-art-chunk') and value:
                self.urls.add(value)
                if key in ('src', 'data-art-chunk') and not comparison:
                    self.inline_assets.add(value)


def local_path(root, origin, url, tracked=None):
    # Social previews need absolute public URLs, but remain local dependencies.
    if url.startswith(SITE_BASE):
        url = '/' + url[len(SITE_BASE):]
    parts = urlsplit(url)
    if parts.scheme or parts.netloc or not parts.path:
        return None
    target = ((root if parts.path.startswith('/') else origin.parent) /
              unquote(parts.path).lstrip('/')).resolve()
    target.relative_to(root.resolve())
    if not target.is_file() and (tracked is None or target.relative_to(root) not in tracked):
        raise ValueError(f'Missing gallery asset: {target.relative_to(root)}')
    return target


def share_detail_styles(output, written):
    """Store the repeated detail-page CSS once per distinct style.

    The stylesheet stays beside the pages so its relative asset URLs resolve
    exactly as they did inline. Dependencies were already collected from the
    inline CSS, including when the staged HTML came from the cache.
    """
    styles = set()
    for name in sorted(written):
        if name.parent != Path('icons') or name.suffix != '.html':
            continue
        file = output / name
        head, end, rest = file.read_bytes().partition(b'</head>')
        if not end:
            continue

        def replace(match):
            css = match[1]
            if len(css) < 4_096:
                return match[0]
            # Document-relative fragments and query URLs must retain their
            # original base document when the stylesheet moves.
            if any(url.startswith(('#', '?')) for url in CSS_URL.findall(css.decode())):
                return match[0]
            asset = name.with_name('_detail-' + hashlib.sha256(css).hexdigest() + '.css')
            if asset in written:
                raise ValueError(f'Gallery style filename already exists: {asset}')
            if asset not in styles:
                (output / asset).write_bytes(css)
                styles.add(asset)
            return b'<link rel="stylesheet" href="' + asset.name.encode('ascii') + b'">'

        shared = DETAIL_STYLE.sub(replace, head)
        if shared != head:
            file.write_bytes(shared + end + rest)
    return styles


def assemble(root, output, download_base=DOWNLOAD_BASE, cache=None, git_source=False):
    root, output = root.resolve(), output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    pending = [root / name for name in ('index.html', 'icons.html', 'catalog.json', 'icons.json',
                                      'LICENSE', 'OFL.txt', 'FONT-LICENSES.txt')]
    # The private checkout is built before assembly. Include its complete,
    # explicit browser distribution: OAuth, privacy and agent routes are reached from
    # JavaScript and therefore are not discoverable by the HTML reference scan.
    # Never recursively copy the private source checkout or source maps.
    if (root / 'editor/index.html').is_file():
        for name in ('index.html', 'app.js', 'app.css', 'oauth.html', 'privacy.html',
                     'agents.html', 'document-schema.json', 'agent-tools.json',
                     'LICENSE.txt', 'THIRD-PARTY.txt'):
            file = root / 'editor' / name
            if not file.is_file():
                raise ValueError(f'Missing editor distribution file: {name}')
            pending.append(file)
    tracked = committed_files(root) if git_source else None
    artwork_base = download_base
    if git_source and download_base == DOWNLOAD_BASE:
        revision = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=root, text=True).strip()
        artwork_base = download_base.removesuffix('main/') + revision + '/'
    written = set()
    reused = 0
    while pending:
        batch = sorted({file for file in pending if file.relative_to(root) not in written
                        and file.suffix.lower() not in ('.pdf', '.zip')})
        pending = []
        missing = []
        for file in batch:
            key = stage_cache_key(root, file, download_base, tracked) if cache else None
            dependencies = restore_staged(root, output, file, cache, key, tracked) if cache else None
            if dependencies is None:
                missing.append((file, key))
            else:
                pending.extend(dependencies)
                written.add(file.relative_to(root))
                reused += 1
        if git_source and missing:
            materialize(root, [file for file, _ in missing], tracked)
        for file, key in missing:
            relative = file.relative_to(root)
            dependencies = []
            references = stage_file(root, output, file, dependencies, download_base, cache, tracked, artwork_base)
            if cache:
                save_staged(root, output, file, cache, key, references, dependencies)
            pending.extend(dependencies)
            written.add(relative)
    written.update(share_detail_styles(output, written))
    total = sum((output / name).stat().st_size for name in written)
    if total > 1_000_000_000:
        raise ValueError(f'Published site exceeds 1 GB: {total:,} bytes')
    if cache:
        signature = hashlib.sha256()
        for name in sorted(written):
            signature.update(name.as_posix().encode() + b'\0')
            signature.update(hashlib.sha256((output / name).read_bytes()).digest())
        cache.mkdir(parents=True, exist_ok=True)
        (cache / 'candidate.json').write_text(json.dumps({'sha256': signature.hexdigest()}) + '\n')
        print(f'Reused {reused:,} staged files; prepared {len(written) - reused:,} changed or uncached files.')
    return total, len(written)


def stage_file(root, output, file, pending, download_base, cache, tracked, artwork_base=None):
    relative = file.relative_to(root)
    destination = output / relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    referenced = set()
    if file.suffix in ('.html', '.css'):
        content = file.read_text()
        if file.suffix == '.html' and '</body>' in content:
            helper = os.path.relpath(root / 'site/unpack-art.js', file.parent)
            # The outer staged-file cache also stores the packed artwork.
            content = pack_detail_artwork(content, Path(helper).as_posix())
        # Encoded artwork can contain text that looks like a CSS url().
        references = set(CSS_URL.findall(PACKED_SVG_SCRIPT.sub('', content)))
        downloads, comparisons, inline = set(), set(), set(references)
        if file.suffix == '.html':
            parser = References(); parser.feed(content)
            references.update(parser.urls)
            downloads, comparisons = parser.downloads, parser.comparison_images
            inline.update(parser.inline_assets)
        for url in sorted(references):
            target = local_path(root, file, url, tracked)
            if target is None:
                continue
            referenced.add(target.relative_to(root).as_posix())
            remote_asset = target.suffix.lower() in ('.pdf', '.zip') or url in downloads or url in comparisons
            if remote_asset:
                remote = download_base + quote(target.relative_to(root).as_posix())
                fragment = urlsplit(url).fragment
                if fragment:
                    remote += '#' + fragment
                if f'data-source-svg="{url}"' in content:
                    preview_url = (artwork_base or download_base) + quote(target.relative_to(root).as_posix())
                    content = content.replace(f'data-source-svg="{url}" href="{url}"',
                                              f'data-source-svg="{preview_url}" href="{preview_url}"')
                if url in comparisons:
                    content = content.replace('src="' + url + '"', 'src="' + remote + '"')
                if url in downloads or target.suffix.lower() in ('.pdf', '.zip'):
                    content = content.replace('href="' + url + '"', 'href="' + remote + '"')
            if not remote_asset or url in inline:
                pending.append(target)
        destination.write_text(content)
    else:
        shutil.copyfile(file, destination)
    return referenced


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=REPO / '_site')
    parser.add_argument('--cache', type=Path, help='Reuse prepared site files between builds')
    parser.add_argument('--git-source', action='store_true',
                        help='Fetch missing inline assets from HEAD in a sparse checkout')
    args = parser.parse_args()
    total, count = assemble(REPO, args.output, cache=args.cache, git_source=args.git_source)
    print(f'Staged {count:,} files, {total / 1_000_000:.1f} MB, in {args.output}')
    if args.cache and os.environ.get('GITHUB_OUTPUT'):
        published = args.cache / 'published.json'
        changed = not published.is_file() or published.read_bytes() != (args.cache / 'candidate.json').read_bytes()
        with open(os.environ['GITHUB_OUTPUT'], 'a') as output:
            print(f'changed={str(changed).lower()}', file=output)
