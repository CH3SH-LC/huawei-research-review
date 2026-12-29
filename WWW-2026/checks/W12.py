# FairFS: Addressing Deep Feature Selection Biases for Recommender System
# https://arxiv.org/pdf/2602.20001v1
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'W12.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='b9d50079dbe4df702e6ed64268b9e2f3fa9851806c934e54f7b0e1187b3b9042'
with fitz.open(p) as pdf:
 assert len(pdf)==11
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 5]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert 'first derivative' in page(5) and all(f'({j})' in page(5) for j in [11,12,13])
alpha=2
x=3/(1+alpha)
y=3-alpha/2
def f(q):return (3-q)**2+alpha*max(q,0)**2
def df(q):return 2*(q-3)+2*alpha*q
print(x,y,f(x),f(y),df(x),df(y))
assert 0<x<y and (f(x),f(y),df(x),df(y))==(6,9,0,6)

