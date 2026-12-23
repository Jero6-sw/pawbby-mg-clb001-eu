#!/usr/bin/env python3
from pathlib import Path
import re
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    '_config.yml',
    'index.md',
    'README.md',
    'CONTRIBUTING.md',
    '_layouts/default.html',
    '_includes/sidebar.html',
    'assets/css/style.css',
    'docs/vue-ensemble.md',
    'docs/fonctionnement.md',
    'docs/carte-electronique.md',
    'docs/gd32f305.md',
    'docs/wbr3.md',
    'docs/uart.md',
    'docs/jlink.md',
    'docs/mesures.md',
    'docs/sources.md',
]
EXPECTED_PERMALINKS = {
    '/',
    '/docs/vue-ensemble.html',
    '/docs/fonctionnement.html',
    '/docs/carte-electronique.html',
    '/docs/gd32f305.html',
    '/docs/wbr3.html',
    '/docs/uart.html',
    '/docs/jlink.html',
    '/docs/mesures.html',
    '/docs/sources.html',
}

errors = []
config_text = (ROOT / '_config.yml').read_text(encoding='utf-8')
if 'jekyll-relative-links' not in config_text:
    errors.append('Plugin jekyll-relative-links absent')
for relative in REQUIRED:
    if not (ROOT / relative).is_file():
        errors.append(f'Fichier requis absent : {relative}')

markdown_files = sorted(path for path in ROOT.rglob('*.md') if '.git' not in path.parts)
site_files = [ROOT / 'index.md'] + sorted((ROOT / 'docs').glob('*.md'))
permalinks = set()
for path in site_files:
    text = path.read_text(encoding='utf-8')
    if not text.startswith('---\n'):
        errors.append(f'Front matter absent : {path.relative_to(ROOT)}')
        continue
    match = re.search(r'^permalink:\s*["\']?([^"\'\n]+)', text, re.MULTILINE)
    if not match:
        errors.append(f'Permalien absent : {path.relative_to(ROOT)}')
        continue
    permalink = match.group(1).strip()
    if permalink in permalinks:
        errors.append(f'Permalien dupliqué : {permalink}')
    permalinks.add(permalink)

for expected in sorted(EXPECTED_PERMALINKS - permalinks):
    errors.append(f'Permalien attendu absent : {expected}')

link_pattern = re.compile(r'\[[^\]]*\]\(([^)]+)\)')
liquid_pattern = re.compile(r"\{\{\s*'([^']+)'\s*\|\s*relative_url\s*\}\}")
for path in markdown_files + [ROOT / '_layouts/default.html', ROOT / '_includes/sidebar.html']:
    text = path.read_text(encoding='utf-8')
    if path.suffix == '.md' and ('{{' in text or '}}' in text):
        errors.append(f'Balise Liquid interdite dans {path.relative_to(ROOT)}')
    for match in link_pattern.finditer(text):
        target = match.group(1).strip()
        if not target or any(token in target for token in ('{{', '}}')):
            continue
        if target.startswith(('http://', 'https://', 'mailto:', '#', '/')):
            continue
        target = target.split('#', 1)[0].split()[0]
        if target and not (path.parent / target).resolve().exists():
            errors.append(f'Lien local cassé dans {path.relative_to(ROOT)} : {target}')
    for match in liquid_pattern.finditer(text):
        target = match.group(1)
        if target in EXPECTED_PERMALINKS:
            if target not in permalinks:
                errors.append(f'Cible Liquid absente : {target}')
        elif target.startswith('/assets/'):
            if not (ROOT / target.lstrip('/')).is_file():
                errors.append(f'Asset Liquid absent : {target}')
        elif target != '/':
            errors.append(f'Cible Liquid inconnue : {target}')


def check_jpeg(path):
    data = path.read_bytes()
    if not data.startswith(b'\xff\xd8'):
        errors.append(f'JPEG invalide : {path.name}')
        return
    pos = 2
    while pos + 4 <= len(data) and data[pos] == 0xff:
        marker = data[pos + 1]
        if marker == 0xda:
            break
        if marker == 0x01 or 0xd0 <= marker <= 0xd7:
            pos += 2
            continue
        length = int.from_bytes(data[pos + 2:pos + 4], 'big')
        end = pos + 2 + length
        if end > len(data):
            errors.append(f'Segment JPEG tronqué : {path.name}')
            return
        payload = data[pos + 4:end]
        if marker == 0xe1 and payload.startswith(b'Exif\x00\x00'):
            tiff = payload[6:]
            if len(tiff) < 8 or tiff[:2] not in (b'II', b'MM'):
                errors.append(f'EXIF invalide : {path.name}')
                return
            endian = '<' if tiff[:2] == b'II' else '>'
            ifd0 = struct.unpack_from(endian + 'I', tiff, 4)[0]
            count = struct.unpack_from(endian + 'H', tiff, ifd0)[0]
            for index in range(count):
                offset = ifd0 + 2 + index * 12
                tag = struct.unpack_from(endian + 'H', tiff, offset)[0]
                if tag == 0x8825:
                    errors.append(f'Métadonnée GPS présente : {path.name}')
                if tag != 0x0112:
                    errors.append(f'EXIF non minimal dans {path.name} : tag 0x{tag:04x}')
        pos = end

images = sorted((ROOT / 'assets/images').glob('*.jpg'))
if not images:
    errors.append('Aucune image JPEG trouvée')
for image in images:
    check_jpeg(image)

if errors:
    print('\n'.join(f'ERREUR: {error}' for error in errors))
    sys.exit(1)
print(f'OK: {len(markdown_files)} fichiers Markdown, {len(permalinks)} permaliens, {len(images)} images; liens et métadonnées valides.')
