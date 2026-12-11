#!/usr/bin/env python3
"""Find new OpenAlex works and DOI candidates for unlinked publications."""
import html
import json
import os
from pathlib import Path
import re
import sys
import time
import unicodedata
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode, unquote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
HOME = ROOT / 'site/content/home/home.md'
OUTPUT = ROOT / 'publication-candidates.md'
IGNORE = ROOT / 'scripts/publication-ignore.json'
AUTHOR = 'A5109580043'


def title_key(value):
    value = unicodedata.normalize('NFKC', html.unescape(value)).casefold()
    return ''.join(c for c in value if c.isalnum())


def doi_key(value):
    value = unquote(value or '').strip().lower()
    return re.sub(r'^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)', '', value).rstrip('.,')


def existing_publications(content):
    match = re.search(r'\{\{< text-section title="論文・発表"[^>]*>\}\}(.*?)\{\{< /text-section >\}\}', content, re.S)
    if not match:
        raise ValueError('publication section not found; refusing to generate candidates')
    links = re.findall(r'^- \[([^\]]+)\]\(([^)]+)\)', match.group(1), re.M)
    if not links:
        raise ValueError('no publication entries found; refusing to generate candidates')
    unlinked = re.findall(r'^- \*\*([^*]+)\*\*(?=<span class="publication-authors">)', match.group(1), re.M)
    return ({title_key(t) for t, _ in links} | {title_key(t) for t in unlinked},
            {doi_key(u) for _, u in links if re.match(r'https?://(?:dx\.)?doi\.org/', u, re.I)},
            {title_key(t): t for t in unlinked})


def get_json(url, *, openalex=False):
    headers = {'User-Agent': 'publication-candidates/1.0 (https://github.com/tma15/tma15.github.com)'}
    key = os.environ.get('OPENALEX_API_KEY')
    if openalex and key:
        headers['Authorization'] = 'Bearer ' + key
    for attempt in range(3):
        try:
            with urlopen(Request(url, headers=headers), timeout=30) as response:
                return json.load(response)
        except HTTPError as e:
            if e.code == 404 and not openalex:
                return None
            if e.code not in (429, 500, 502, 503, 504) or attempt == 2:
                raise
            time.sleep(min(int(e.headers.get('Retry-After', '2')) if e.headers.get('Retry-After', '2').isdigit() else 2, 30))
        except URLError:
            if attempt == 2:
                raise
            time.sleep(2)


def fetch_works():
    works = []
    page = 1
    while True:
        query = urlencode({'filter': 'authorships.author.id:' + AUTHOR, 'per-page': 100, 'page': page})
        data = get_json('https://api.openalex.org/works?' + query, openalex=True)
        works.extend(data['results'])
        if len(works) >= data['meta']['count']:
            return works
        if not data['results'] or page >= 100:
            raise ValueError('OpenAlex pagination incomplete')
        page += 1


def safe(value):
    return str(value or '不明').replace('\n', ' ').replace('\r', ' ').replace('|', '\\|')


def render(works, content, ignored, crossref):
    titles, dois, unlinked = existing_publications(content)
    ignored_ids = set(ignored.get('openalex_ids', []))
    ignored_dois = {doi_key(x) for x in ignored.get('dois', [])}
    ignored_titles = {title_key(x) for x in ignored.get('titles', [])}
    candidates = []
    url_candidates = []
    for work in sorted(works, key=lambda w: (-(w.get('publication_year') or 0), w.get('display_name') or '', w.get('id') or '')):
        title = work.get('display_name') or ''
        doi = doi_key(work.get('doi'))
        wid = (work.get('id') or '').rsplit('/', 1)[-1]
        if not title or not wid:
            raise ValueError('OpenAlex work missing title or ID')
        if wid in ignored_ids or (doi and doi in ignored_dois) or title_key(title) in ignored_titles:
            continue
        if title_key(title) in unlinked:
            if doi and doi not in dois:
                url_candidates.append((work, doi))
            continue
        if (doi and doi in dois) or title_key(title) in titles:
            continue
        candidates.append((work, doi))
    if not candidates and not url_candidates:
        return None
    lines = ['# 論文とURLの追加候補', '', 'OpenAlex の著者 ID に基づく候補です。本人の論文か、著者・掲載先・年・Long／Short、既存項目やプレプリントとの関係を確認してください。Crossref は DOI が登録されている場合の参考情報です。', '', '論文の掲載やURLの追加は `site/content/home/home.md` を手動で編集してください。対象外は `scripts/publication-ignore.json` に OpenAlex ID などを追加すると次回以降除外できます。', '']
    if url_candidates:
        lines += ['## 既存論文のURL追加候補', '', 'タイトルが一致するURL未掲載の論文です。著者・掲載先・年と出版版を確認し、適切なら業績一覧にDOIを追加してください。', '']
        for work, doi in url_candidates:
            authors = ', '.join(a.get('author', {}).get('display_name', '') for a in work.get('authorships', []))
            location = work.get('primary_location') or {}
            venue = (location.get('source') or {}).get('display_name')
            lines += [f"### {safe(work.get('display_name'))}", '', f"- DOI: https://doi.org/{doi}", f"- OpenAlex: {safe(work['id'])}", f"- 著者: {safe(authors)}", f"- 年: {safe(work.get('publication_year'))}", f"- 掲載先: {safe(venue)}", '']
    if candidates:
        lines += ['## 未掲載の論文候補', '']
    for work, doi in candidates:
        cr = crossref(doi) if doi else None
        message = cr.get('message', {}) if cr else {}
        authors = ', '.join(a.get('author', {}).get('display_name', '') for a in work.get('authorships', []))
        location = work.get('primary_location') or {}
        venue = (location.get('source') or {}).get('display_name')
        cr_authors = ', '.join(' '.join(filter(None, (a.get('given'), a.get('family')))) for a in message.get('author', []))
        lines += [f"### {safe(work.get('display_name'))}", '', f"- OpenAlex: {safe(work['id'])}", f"- 著者: {safe(authors)}", f"- 年: {safe(work.get('publication_year'))}", f"- 掲載先: {safe(venue)}", f"- 種別: {safe(work.get('type'))}", f"- DOI: {('https://doi.org/' + doi) if doi else 'なし'}", f"- Crossref: {safe((message.get('title') or ['不明'])[0]) if cr else ('DOI 未登録または取得対象外' if doi else 'DOI なし')}", f"- Crossref 著者: {safe(cr_authors)}", f"- Crossref 掲載先: {safe((message.get('container-title') or [None])[0])}", f"- Crossref 年: {safe((message.get('published', {}).get('date-parts') or [[None]])[0][0])}", '']
    return '\n'.join(lines)


def main():
    ignored = json.loads(IGNORE.read_text(encoding='utf-8'))
    def crossref(doi):
        return get_json('https://api.crossref.org/works/' + quote(doi, safe=''))
    result = render(fetch_works(), HOME.read_text(encoding='utf-8'), ignored, crossref)
    if result is None:
        OUTPUT.unlink(missing_ok=True)
    else:
        OUTPUT.write_text(result, encoding='utf-8')
    print('候補あり' if result else '新しい候補なし')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, OSError) as exc:
        print(f'候補の取得に失敗しました: {exc}', file=sys.stderr)
        sys.exit(1)
