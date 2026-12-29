"""Offline integrity and evidence checks. See VERIFY.md for limits."""
from pathlib import Path
import csv
import hashlib
import json
import re
import sys

ROOT = Path(__file__).resolve().parent

def read(path):
    return (ROOT / path).read_text(encoding='utf-8-sig')

def check(condition, description):
    if not condition:
        raise ValueError(description)

def local(path):
    full = (ROOT / path).resolve()
    check(ROOT in full.parents and full.is_file(), f'Missing or outside package: {path}')
    return full

def file_hash(path):
    h = hashlib.sha256()
    with local(path).open('rb') as f:
        for chunk in iter(lambda: f.read(262144), b''):
            h.update(chunk)
    return h.hexdigest()

def verify_hashes():
    files = {}
    for line in read('SHA256SUMS.txt').splitlines():
        expected, path = line.split('  ', 1)
        check(path not in files and file_hash(path) == expected, path)
        files[path] = expected
    print('SHA-256:', len(files))
    return files

def links(path):
    count = 0
    for value in re.findall(r'\]\(([^)\s]+)\)', read(path)):
        href, _, anchor = value.partition('#')
        if href.startswith('https://'):
            continue
        target = local(path.parent / href if href else path)
        if anchor == 'english':
            check('id="english"' in read(target), value)
        if anchor.startswith('page='):
            check(1 <= int(anchor[5:]) <= pages[target], value)
        if re.fullmatch(r'L\d+', anchor):
            check(read(target).splitlines()[int(anchor[1:])-1].startswith('def ' + path.stem + '('), value)
        count += 1
    return count

def verify_images(paper):
    import pymupdf as pdf
    with pdf.open(local(paper['file'])) as doc:
        check(len(doc) == paper['pages'], paper['file'])
        for e in paper['evidence']:
            page = doc[e['page'] - 1]
            actual = page.get_pixmap(matrix=pdf.Matrix(2.5, 2.5), clip=pdf.Rect(e['rect']),
                                     alpha=False, annots=False)
            saved = pdf.Pixmap(str(local(e['file'])))
            check((actual.width, actual.height, actual.samples) ==
                  (saved.width, saved.height, saved.samples), e['file'])

from html.parser import HTMLParser

class Reader(HTMLParser):
    """Check static destinations and the list/report pairing without running JavaScript."""
    def __init__(self):
        super().__init__()
        self.articles = []
        self.buttons = []
        self.images = []
        self.ids = set()
        self.nlinks = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            check(a['id'] not in self.ids, 'duplicate HTML id: ' + a['id'])
            self.ids.add(a['id'])
        if tag == 'article':
            self.articles.append(a['id'])
        if 'data-key' in a:
            self.buttons.append(a['data-key'])
        if tag == 'img':
            self.images.append(a['src'])
        for key in ('src', 'href'):
            if key not in a:
                continue
            url = a[key]
            if tag == 'a' and (url.startswith('https://') or url.startswith('#')):
                continue
            href, _, fragment = url.partition('#')
            f = local(href)
            if fragment.startswith('page='):
                check(1 <= int(fragment[5:]) <= pages[f], url)
            self.nlinks += 1

def verify_reader(rows, excerpts):
    h = Reader()
    html = read('index.html')
    h.feed(html)
    h.close()
    check(h.articles == h.buttons and set(h.articles) == {r['code'] for r in rows}, 'reader entries')
    check(len(h.images) == len(excerpts) and set(h.images) == excerpts, 'reader images')
    check('connect-src &#x27;none&#x27;' in html or "connect-src 'none'" in html, 'network restriction')
    print('Reader entries and local destinations:', len(h.articles), h.nlinks)


def main():
    hashes = verify_hashes()
    rows = json.loads(read('manifest.json'))
    with local('sources.csv').open(encoding='utf-8-sig', newline='') as f:
        register = list(csv.DictReader(f))
    check(len(register) == len(rows) == len({r['doi'] for r in rows}), 'duplicate DOI or count')
    check(len(rows) == len({r['code'] for r in rows}), 'duplicate ID')
    indices = [Path('README.md'), Path('index.en.md')]
    excerpts = set()
    for a, row in zip(rows, register):
        k = a['code']
        check({key: str(v) for key, v in a.items() if key != 'evidence'} == row, k)
        check(a['sha256'] == hashes[a['file']], k)
        pages[local(a['file'])] = a['pages']
        meta = json.loads(read(f'metadata/{k}.json'))
        check(meta['DOI'].lower() == a['doi'].lower() and meta['publisher'] == 'IEEE', k)
        check(meta['title'][0] == a['title'] and 'WACV' in meta['container-title'][0], k)
        check(any('huawei' in json.dumps(org).lower() and
                  author['given'] + ' ' + author['family'] == a['author_example']
                  for author in meta['author'] for org in author['affiliation']), k)
        report = read(a['report'])
        for field in ('title', 'issue_zh', 'issue_en', 'file', 'sha256', 'doi', 'cvf', 'cvf_pdf', 'mirror', 'metadata'):
            check(a[field] in report, k + ' ' + field)
        for index, field in zip(indices, ('issue_zh', 'issue_en')):
            text = read(index)
            check(a['report'] in text and a[field] in text and a['file'] in text, k)
        for e in a['evidence']:
            check(e['file'] in hashes and e['file'] in report and e['file'] not in excerpts, e['file'])
            excerpts.add(e['file'])
        if '--images' in sys.argv:
            verify_images(a)
    check({x for x in hashes if x.startswith('papers/')} == {r['file'] for r in rows}, 'paper list')
    check({x for x in hashes if x.startswith('reports/')} == {r['report'] for r in rows}, 'report list')
    check({x for x in hashes if x.startswith('evidence/')} == excerpts, 'excerpt list')
    print('Papers:', len(rows), 'Pages:', sum(pages.values()), 'Excerpts:', len(excerpts))
    verify_reader(rows, excerpts)
    print('Local links:', sum(links(Path(f)) for f in hashes if f.endswith('.md')))
    if '--images' in sys.argv:
        print('All excerpt pixels match the enclosed PDFs.')
    print('Run recalculate.py separately for the arithmetic checks.')

pages = {}
if __name__ == '__main__':
    main()
