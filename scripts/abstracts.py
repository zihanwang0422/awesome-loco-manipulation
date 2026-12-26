"""Refresh weekly author abstracts without changing the selection or curated files."""
import html
import json
import re
import sys
import time
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

import library

UA = 'awesome-loco-manipulation/1.0 (+https://github.com/zihanwang0422/awesome-loco-manipulation)'
AID = re.compile(r'\d{4}\.\d{4,5}')


def get(url):
    with urlopen(Request(url, headers={'User-Agent': UA}), timeout=10) as r:
        return r.read(4_000_000).decode('utf-8')


def clean(value):
    text = ' '.join((value or '').split())
    if 60 <= len(text) <= 12000 and not text.endswith(('...', '…')):
        return text


def alpha(page, aid):
    # The description meta tag is a truncated preview. The JSON-LD field is complete.
    for raw in re.findall(r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', page, re.S | re.I):
        try:
            record = json.loads(raw)
        except ValueError:
            continue
        if (isinstance(record, dict) and record.get('@type') == 'ScholarlyArticle'
                and record.get('url', '').rstrip('/') == 'https://www.alphaxiv.org/abs/' + aid):
            return clean(record.get('abstract'))


def atom(xml, ids):
    for entry in ET.fromstring(xml).findall('{*}entry'):
        key = entry.findtext('{*}id', '').rsplit('/', 1)[-1].split('v')[0]
        text = clean(entry.findtext('{*}summary'))
        if key in ids and text:
            yield key, text


def openalex(record, doi):
    if (record.get('doi') or '').lower() != 'https://doi.org/' + doi:
        return
    index = record.get('abstract_inverted_index') or {}
    tokens = sorted((n, word) for word, positions in index.items() for n in positions)
    return clean(' '.join(word for _, word in tokens))


def crossref(record, doi):
    if record.get('DOI', '').lower() == doi:
        text = html.unescape(re.sub('<[^>]+>', ' ', record.get('abstract') or ''))
        return clean(re.sub(r'^\s*abstract\b\s*', '', text, flags=re.I))


def refresh(papers, old, today, fetch=get, pause=time.sleep):
    records, missing = {}, []
    deadline = time.monotonic() + 480
    blocked = set()
    def read(base, suffix, parse, delay=0.5):
        if base in blocked or time.monotonic() >= deadline:
            return
        pause(delay)
        try:
            return parse(fetch(base + suffix))
        except Exception as exc:
            if isinstance(exc, HTTPError) and exc.code in (403, 429):
                blocked.add(base)
            print('Metadata unavailable', base, type(exc).__name__)

    for paper in papers:
        key = paper['id']
        prior = old.get(key, {})
        if prior.get('date') == paper['date'] and (prior.get('abstract') or prior.get('checked') == today):
            records[key] = prior
            continue
        row = records[key] = dict(date=paper['date'])
        if prior.get('brief'):
            row['brief'] = prior['brief']
        if AID.fullmatch(key):
            text = read('https://www.alphaxiv.org/abs/', key, lambda s: alpha(s, key), 1)
            if text:
                row.update(abstract=text, source='alphaXiv')
            else:
                missing.append(key)
        elif key.startswith('10.'):
            suffix = quote(key, safe='/')
            text = read('https://api.openalex.org/works/https://doi.org/', suffix,
                        lambda s: openalex(json.loads(s), key))
            if text:
                row.update(abstract=text, source='OpenAlex')
            else:
                text = read('https://api.crossref.org/works/', suffix,
                            lambda s: crossref(json.loads(s)['message'], key))
                if text:
                    row.update(abstract=text, source='Crossref')
    for i in range(0, len(missing), 40):
        ids = missing[i:i+40]
        result = read('https://export.arxiv.org/api/query?id_list=', ','.join(ids) + '&max_results=40',
                      lambda s: dict(atom(s, ids)), 3.2)
        for key, text in (result or {}).items():
            records[key].update(abstract=text, source='arXiv')
    for key, row in records.items():
        if row.get('abstract'):
            row.pop('brief', None)
        else:
            if not AID.fullmatch(key):
                row['checked'] = today
            print('Pending abstract:', key[:100])
    return records


if __name__ == '__main__':
    end = library.today()
    tables, _ = library.curated({f: Path(f).read_text().splitlines() for f in library.FILES})
    papers, _ = library.weekly(end, tables)
    data = refresh(papers, library.abstract_cache(), str(end))
    Path(sys.argv[1]).write_text(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + '\n')
    print('Author abstracts:', sum(bool(r.get('abstract')) for r in data.values()), '/', len(papers))
