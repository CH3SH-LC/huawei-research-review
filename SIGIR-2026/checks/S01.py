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

