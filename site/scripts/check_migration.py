#!/usr/bin/env python3
"""Check that the generated site keeps the URLs and local images of the old site."""
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

root = Path(__file__).resolve().parents[2]
output = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else root / 'site/public'
old_map = root / 'sitemap.xml'
missing = []
for item in ET.parse(old_map).getroot():
    loc = next((child.text for child in item if child.tag.endswith('loc')), None)
    if loc:
        path = unquote(urlsplit(loc).path).lstrip('/')
        if not (output / path / 'index.html').is_file():
            missing.append('/' + path)

class Images(HTMLParser):
    def handle_starttag(self, tag, attrs):
        if tag != 'img':
            return
        src = dict(attrs).get('src', '')
        if src.startswith('/img/') and not (output / unquote(urlsplit(src).path).lstrip('/')).is_file():
            missing.append(src)

for page in output.glob('blog/**/index.html'):
    parser = Images()
    parser.feed(page.read_text(encoding='utf-8'))

if missing:
    print('Missing URLs or images:')
    print('\n'.join(sorted(set(missing))))
    sys.exit(1)
print('Old sitemap URLs and local article images are present.')
