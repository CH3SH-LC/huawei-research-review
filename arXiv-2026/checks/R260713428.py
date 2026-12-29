# https://arxiv.org/pdf/2607.13428v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260713428.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='51ba4b467d25219ead99f0e2d890c7b521566209efb38ba8cc326779d18b6ef1'
with fitz.open(pdf) as doc:
    assert len(doc)==14
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 3, 4, 5, 6, 12, 13, 14]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260713428 PDF verified')
assert 'Huawei Noah' in p(1) and 'class prior' in p(3)
assert 'Definition 2 (SAR' in p(4) and '(0,1]' in p(4)
assert 'known true propensity scores' in p(5) and '(8)' in p(5)
assert 'Theorem 1' in p(6) and '(10)' in p(6) and 'maximum absolute value' in p(6)
assert 'E.3 Expectation' in p(12) and 'This indicates that' in p(12)
assert 'E.6 Normalized-weight decomposition' in p(13) and 'E.7 Known-propensity' in p(13)
assert 'McDiarmid' in p(14) and 'Lmax/n' in p(14)
def loss(g,y):return F((min(1,max(-1,g))-y)**2,4)
g=[-1,-1]+[0]*8
y=[1,1]+[-1]*8
n=len(y)
Np=y.count(1)
h=[loss(x,1)-loss(x,-1) for x in g]
assert h==[1,1]+[0]*8
truth=sum(loss(x,t) for x,t in zip(g,y))/n
base=sum(loss(x,-1) for x in g)/n
assert truth==F(2,5) and base==F(1,5)
eta=F(1,20)
bound=math.sqrt(math.log(2/eta)/(2*n))
ew=er=tail=0
for S,prob in [(0,F(9,10)),(1,F(1,10))]:
    w=[10*S,1]+[0]*8
    W=sum(w)
    num=F(sum(t*v for t,v in zip(w,h)))
    mu,oracle=num/W,num/Np
    gap=abs(mu-oracle)
    rhs=F(2*abs(W-Np),W)
    assert mu-oracle==(Np-W)*mu/Np
    if S:assert gap==F(9,2)>rhs==F(18,11)
    risk=base+num/n
    ew+=W*prob
    er+=risk*prob
    tail+=prob*(abs(risk-truth)>bound)
    print('S,prob,W,gap,bound,risk',S,prob,W,gap,rhs,risk)
assert ew==Np and er==truth and tail==F(1,10)>eta
print('mean W, mean risk, theorem bound, tail, eta',ew,er,bound,tail,eta)
