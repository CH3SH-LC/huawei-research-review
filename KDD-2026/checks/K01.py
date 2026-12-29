# OneDB: A Distributed Multi-Metric Data Similarity Search System.
# https://arxiv.org/pdf/2507.04256v1
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'K01.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='37d17fa6ff8cc69e80a14169e780de5f0c49e7ab997068c534311f7996b88fe2'
with fitz.open(p) as pdf:
 assert len(pdf)==14
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 5, 8, 9]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert 'Definition III.1' in page(5) and 'Definition III.2' in page(5) and '[0, 1]' in page(5)
assert 'Lemma VI.1' in page(8) and 'Lemma VI.2' in page(9)
r=.25
assert all(lo>r for lo in [.5,.5]) and .2*.5+.2*.5<=r
assert .1<=r/(.5+.5) and .5*.1+.5*.8>r
print("Global false negative at 0.20, local non-answer at 0.45")

