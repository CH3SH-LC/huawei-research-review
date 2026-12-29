# Public author manuscript https://arxiv.org/pdf/2609.38536v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260938536.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='34f95709dcf18f0d2991aa57209c4e5a8330ca9d702fe37c093fb98d82c9feaf'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

from fractions import Fraction as F
assert 'only when the marginal is flat' in p(4)
assert 'or in the argmax limit' in p(17)
assert 'Task-blind multiplicative corruption' in p(3) and 'Coherent conditionals' in p(15)
def posterior(a,b):
 # First task probabilities conditional on each action, equal priors and zero distortion.
 x=(a,1-a)
 m=((a+b)/2,1-(a+b)/2)
 return x,m,tuple(t/(2*u) for t,u in zip(x,m))
x,m,q=posterior(F(4,5),F(8,15))
r=tuple(u*u/sum(v*v for v in q) for u in q)
assert r==x and m[0]!=m[1]
print('m, posterior, beta=2 policy',m,q,r)
x,m,q=posterior(F(3,5),F(9,10))
assert x[0]>x[1] and q[0]<q[1]
print('Opposite maxima',x,q)
