# https://arxiv.org/pdf/2609.09258v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260909258.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='46de9af641ff4c58adb253a63abcede79cfbc01b0ee0f3ae3807f480e91c0e3c'
with fitz.open(pdf) as doc:
    assert len(doc)==25
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 2, 3, 5, 6, 7, 10, 11, 14, 15, 17, 24, 25]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260909258 PDF verified')
assert 'Published [Unpublished]' in p(1)
assert all(k in p(5) for k in ['(6)','(7)','(8)','all-ones matrix'])
assert 'β > 0' in p(6) and '(10)' in p(6) and '(11)' in p(6)
assert 'Assumption 1' in p(7) and 'Assumption 2' in p(7) and 'Tucker' in p(14)
assert 'Pass-through form' in p(15) and 'Target-direction form' in p(15)
assert 'Theorem 16 (Exact Recovery)' in p(17) and 'minimum-penalty zero-error' in p(24)
assert 'binary entropy' in p(10) and '(13)' in p(11)
assert all(k in p(25) for k in ['(25)','subdominant','(26)'])
x=(1,0,-1)
target=[[F(1,9)+F(i*j,36) for j in x] for i in x]
assert min(map(min,target))>0 and all(sum(row)==F(1,3) for row in target)
minor=target[0][0]*target[1][1]-target[0][1]*target[1][0]
assert minor==F(1,324)
# For all t>0 the row sum is 1/3 and its product with U is x_i/6.
# Verify the unsimplified contraction with exact rational arithmetic.
for t in [F(1),F(1,2),F(1,10),F(1,1000),F(1,10**9)]:
    U=(t,-t)
    N=[(F(1,6)+F(i,12)/t,F(1,6)-F(i,12)/t) for i in x]
    B=[[1+a*b for b in U] for a in U]
    out=[[sum(ni[a]*B[a][b]*nj[b] for a in range(2) for b in range(2)) for nj in N] for ni in N]
    assert out==target
    penalty=sum(a*a for a in U)
    assert penalty==2*t*t
    print('t',t,'P',penalty,'error=0')
# P=0 implies U=V=0, so the output is an outer product with zero minor.
print('target minor',minor)
assert 'All logarithms in this work are base 2' in p(3)
for z in [1e-3,1e-6,1e-12]:
    h=-z*math.log2(z)-(1-z)*math.log1p(-z)/math.log(2)
    assert h/z >= math.log2(1/z)
    kept=4*z*math.log2(8)
    full=kept+4*h
    if z==1e-3:
        assert round(kept,5)==0.012 and round(full,5)==0.05763
    print('z',z,'retained (bits)',kept,'full (bits)',full)
