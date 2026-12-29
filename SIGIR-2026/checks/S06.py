# FollowTable: A Benchmark for Instruction-Following Table Retrieval
# https://arxiv.org/pdf/2605.00400v1
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'S06.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='35c422e72726200f5041e92973f6f19fcac60a37f597327eb0590b2178e351ae'
with fitz.open(p) as pdf:
 assert len(pdf)==12
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 7]}
def page(n):return text[n]
assert 'Huawei' in page(1)

s=page(7).replace('ta- ble','table')
parts=s.split('Table 4 presents')
assert len(parts)==3
x,y=[p.split('we can observe that')[0] for p in parts[1:]]
assert x==y and len(x)>80
print('Two identical introductions:',len(x),'characters between markers')

# Author-version DOI and ISBN fields. Check actual link targets offline.
# Verify the publication record separately using the linked Crossref entry.
from pathlib import Path
import fitz
original=Path(__file__).resolve().parents[1]/'originals'/'S06.pdf'
with fitz.open(original)as src:
    targets=[a for a in src[0].get_links() if 'doi.org/' in a.get('uri','')]
    assert {v['uri'] for v in targets}=={'https://doi.org/10.1145/nnnnnnn.nnnnnnn'}
    assert any(v['from'].x0<300 and v['from'].y0>690 for v in targets)
    assert any(v['from'].x0>300 for v in targets)
    assert 'ACM ISBN 978-x-xxxx-xxxx-x/YYYY/MM' in ' '.join(src[0].get_text().split())
    if original.stem=='S01':
        assert 'Conference’17' in src[1].get_text() and 'July 2017' in src[1].get_text()
    print('Both DOI annotations point to the same template value.')
