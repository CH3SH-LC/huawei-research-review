# Efficient Multi-Cohort Inference for Long-Term Effects and Lifetime Value in A/B Testing with User Learning
# https://arxiv.org/pdf/2604.20777v1
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'S01.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='41c74a576872fb0ae66c100c748bdaa9d02ebef6edb1234f2ddcdfad824b9c6a'
with fitz.open(p) as pdf:
 assert len(pdf)==5
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 2, 3]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert 'throughout all the experiment' in page(2)
assert 'by construction has a lower variance than any individual' in page(3)
from fractions import Fraction as F
N=[1600,100,100]
x,y=[-4,-2,0],[0,-4,-2]
def cov(a,b):return sum(F(i*j,n) for i,j,n in zip(a,b,N))
v1,v2,c=cov(x,x),cov(y,y),cov(x,y)
h=1/(1/v1+1/v2)
u,v=h/v1,h/v2
z=[u*i+v*j for i,j in zip(x,y)]
assert cov(z,z)==h+2*u*v*c==F(656,10000)>v1>h
print('variances, covariance, weights, diagonal, full',*[float(t) for t in (v1,v2,c,u,v,h,cov(z,z))])

# Author-version DOI and ISBN fields. Check actual link targets offline.
# Verify the publication record separately using the linked Crossref entry.
from pathlib import Path
import fitz
original=Path(__file__).resolve().parents[1]/'originals'/'S01.pdf'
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
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest() == "41c74a576872fb0ae66c100c748bdaa9d02ebef6edb1234f2ddcdfad824b9c6a"
    with fitz.open(path) as doc:
        pages = [" ".join(p.get_text().split()) for p in doc]
    assert "arXiv:2604.20777v1" in pages[0]
    assert 'Huawei Ireland Research Centre' in pages[0]
    part = pages[2].split('(1) Compute the estimates',1)[1].split('Such approach',1)[0]
    assert 'for 0 ≤𝑡< 𝑇 and 0 ≤𝑘< 𝑇−𝑡' in part
    assert '1/ ˆ𝜎2' in part and part.count('𝑇−𝑡 𝑘=0')==3
    T=3
    t=0
    for k in range(T-t):
        assert (k,t+k)==(t+k,t+k)
        v=1
        variance=v+v-2*v
        assert variance==0
    t=1
    valid=list(range(T-t))
    printed=list(range(T-t+1))
    assert valid==[0,1] and printed==[0,1,2] and t+printed[-1]==T
    print('t=0 variance:',variance,'t=1 valid:',valid,'printed:',printed)

if __name__=='__main__':
    check(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'S01.pdf')
