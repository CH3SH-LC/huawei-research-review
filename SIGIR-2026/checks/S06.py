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

# 补充核验 / Additional checks for the same source file.
"""Read the specified author PDF and reproduce the supplementary check."""
from pathlib import Path
from math import log2
import sys
import hashlib
import fitz

def check(path):
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest() == "35c422e72726200f5041e92973f6f19fcac60a37f597327eb0590b2178e351ae"
    with fitz.open(path) as doc:
        pages = [" ".join(p.get_text().split()) for p in doc]
    assert "arXiv:2605.00400v1" in pages[0]
    assert 'Kuicai Dong Huawei Noah’s Ark Lab' in pages[0]
    assert 'Instruction Responsiveness Score' in pages[0]
    assert 'The unnormalized responsiveness score' in pages[5]
    assert 'The final IRS is defined' in pages[5] and '𝑆(𝜋𝑞,𝑖, 𝜋𝑞) ≥0' in pages[5]
    assert '∅and' in pages[5] and 'we set IRS = 0' in pages[5]
    assert 'Figure 7: Comparison of nDCG, p-MRR, and IRS' in pages[8]
    assert 'already optimal' in pages[9] and 'both nDCG and IRS correctly assign perfect scores' in pages[9]
    # Figure 7 (right): original and first ranked list, read visually.
    original = 'p1 p2 o1 o2 n1 n2'.split()
    new = 'p1 p2 o1 o2 n1 n2'.split()
    ideal = sorted(original, key=lambda x:'pon'.index(x[0]))
    assert ideal==new==original and {x[0] for x in original}==set('pon')
    def mass(order,label):
        return sum(1/log2(i+1) for i,x in enumerate(order,1) if x.startswith(label))
    def score(order):
        return (mass(order,'p')-mass(original,'p'))-(mass(order,'n')-mass(original,'n'))
    numerator=score(new)
    assert numerator>=0
    denominator=score(ideal)
    assert numerator==denominator==0
    print('Figure 7 right, first point: Eq. (4) gives 0/0, undefined.')

if __name__=='__main__':
    check(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'S06.pdf')
