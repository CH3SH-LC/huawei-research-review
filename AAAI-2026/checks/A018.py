from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A018.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='0b5bf039f7fc91639398954bdff498e125676b2e62a8f07a10c97d45e5e0bb19'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1).split('Abstract')[0]
assert 'Across all evaluated models and benchmarks, our method consistently outperforms' in p(6)
assert '56.0 37.6 - 69.0 72.0 - 70.9 78.0 -' in p(6) and 'Ours 56.0 56.7 50% 68.2 79.5 50% 71.4 79.1 50%' in p(6)
assert '50% sparsity for all methods except Pretrained and LoRA' in p(6)
d=[round(x-y,1) for x,y in zip([56,56.7,68.2,79.5,71.4,79.1],[56,37.6,69,72,70.9,78])]
assert d==[0,19.1,-.8,7.5,.5,1.1]
print(d)

# 补充核查 / Additional checks for the same PDF.
from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A018.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='0b5bf039f7fc91639398954bdff498e125676b2e62a8f07a10c97d45e5e0bb19'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
from statistics import NormalDist
assert 'Huawei' in p(1) and 'Theorem 1.' in p(2)
assert 'E1(p) ≤E3(p) ≤E2(p)' in p(3)
assert 'E2(p) = σ2τ 2 σ2 + τ 2 p + 2 σ4 σ2 + τ 2 Q(tp)' in p(3)
assert 'E3(p) = 2(σ2 + τ 2)Q(tp)' in p(3)
z=NormalDist()
t=2
rate=2*z.cdf(t)-1
Q=z.cdf(t)-.5-t*z.pdf(t)
s2=t2=1
v2=s2+t2
e1=2*s2*Q
e2=s2*t2/v2*rate+2*s2**2/v2*Q
e3=2*v2*Q
assert 0<rate<1 and e1<e2<e3
print(rate,Q,e1,e2,e3,e3-e2)
