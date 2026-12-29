# Proceedings PDF https://proceedings.iclr.cc/paper_files/paper/2026/file/48c292f57f37569241ea9191a507031d-Paper-Conference.pdf
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'I023.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='10a2a18eb2d7d43abccaa0a04c31198f97ec772aeca041bb0a6497785548ecf4'
with fitz.open(pdf) as doc:
    assert len(doc)==22
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 3, 4, 5, 6, 18, 20, 21]}
def p(n):return text[n]
assert 'ICLR 2026' in p(1) and 'Huawei' in p(1)
print('I023 PDF verified')
from itertools import product,permutations
assert all(z in p(5) for z in ['(12)','(13)']) and '(15)' in p(6)
assert all(t in p(18) for t in ('(17)','(19)','(21)')) and '(35)' in p(20) and '(36)' in p(20) and '(45)' in p(21)
def pv(s):
    return [F(1+sum(y>=x for y in s),1+len(s)) for x in s]
alpha=F(1,3)
scores=[math.log(x) for x in (.6,.3,.1)]
assert scores[0]>scores[1]>scores[2]
reverse=[-math.log(x) for x in (.1,.3,.6)]
assert reverse[0]>reverse[1]>reverse[2]
before=after=unique=0
for draws in product(range(3),repeat=6):
    # A, B and C have indices 0, 1 and 2.
    ps=pv([scores[x] for x in draws])
    assert ps==pv([reverse[x] for x in draws])
    unique+=draws.count(0)==1
    for start in (0,3):
        before+=0 in draws[start:start+3]
        after+=any(draws[j]==0 and ps[j]>alpha for j in range(start,start+3))
assert F(unique,729)==F(64,243)
assert F(after,1458)==F(139,243)<1-alpha<F(before,1458)==F(19,27)
print('before, after, required',F(before,1458),F(after,1458),1-alpha)
for order in permutations([.2,.4,.6,.8]):
    ps=pv([math.log(x) for x in order])
    assert F(1,5) not in ps and sorted(ps)==sorted(pv([-math.log(x) for x in order]))
    assert sorted(ps)==[F(i,5) for i in range(2,6)]
    z=[math.log(x) for x in order]
    high=max(z)
    cumulative=F(sum(t<=high for t in z+[high]),5)
    assert cumulative==1 and ps[z.index(high)]==F(2,5)
    keep=[q>F(9,20) for q in ps]
    assert sum(keep)==3 and not all(keep)
assert 1-F(1,8)+F(1,4)==F(9,8)>1
print('random row 3/4, all four 0, separate lower bound 9/8')
