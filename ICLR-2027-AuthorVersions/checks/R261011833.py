# https://arxiv.org/pdf/2610.11833v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261011833.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='9e8fe1570e21b13217915c3f8168e8fe970c502914eff0d5641057d07fa103ea'
with fitz.open(pdf) as doc:
    assert len(doc)==36
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 3, 4, 10, 29, 30]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261011833 PDF verified')
from math import comb
assert 'three disjoint subsets' in p(3) and 'Nnoise = αNtrain' in p(4)
assert 'clean samples' in p(10) and '∆clean = 2α' in p(10)
assert 'corrupted subset' in p(29) and 'without replacement' in p(30)
P=5
N=P*P
neighbors=2*(P-1)
noise=F(neighbors,P)
for m in (5,24):
    alpha=F(m,N)
    printed=alpha*noise
    # Given a clean focal example, sample m from N-1. Count exactly j noisy neighbors.
    freq={j:comb(neighbors,j)*comb(N-1-neighbors,m-j)for j in range(min(neighbors,m)+1)}
    assert sum(freq.values())==comb(N-1,m)
    clean=F(sum(j*count for j,count in freq.items()),P*comb(N-1,m))
    assert clean==printed*F(N,N-1)
    print('replacement count',m,'fixed clean mean',clean,'printed clean mean',printed,'noisy mean',noise)
    if m==5:assert clean==F(1,3) and printed==F(8,25)
    if m==24:assert clean==noise==F(8,5) and noise-printed==F(8,125)

# Prior findings in the same manuscript
# pp. 6,31. X=Y=Z=(1-s)^(-1) has derivative (1-s)^(-2)=YZ.
import cmath
P=5
C,lam=F(1), F(1,2)
assert 1 < C/lam
print('common t*',-math.log(1-lam/C)/lam)
for s in (0,F(1,2),F(99,100)):
    u=F(1)/(1-s)
    assert F(1)/(1-s)**2 == u*u
    energies=[3*u*u]*4
    assert energies[0]/sum(energies)==F(1,4)
    assert sum([energies[0],energies[3]])/sum(energies)==F(1,2)
print('individual share 1/4, conjugate pair share 1/2')
# pp. 5-6, shift x=1 and r=1.
f=[cmath.exp(-2j*math.pi*y/P)/math.sqrt(P) for y in range(P)]
multiplier=(f[1]/P)/f[0]
printed=cmath.exp(2j*math.pi/P)/P
assert abs(multiplier-printed)>0.1
print('row 0 multiplier',multiplier,'printed',printed)
# pp. 10,32
for ns in ((3,3,3),(4,3,2),(5,2,2)):
    pairs=sum(n**2 for n in ns)
    per_example=sum(n*n for n in ns for _ in range(n))
    assert pairs!=per_example
    print(ns,'ordered pairs',pairs,'sum of per-example squares',per_example)
