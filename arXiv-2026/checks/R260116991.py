# Public author manuscript https://arxiv.org/pdf/2601.16991v3
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260116991.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='4017c2d33850113d7a2623e4ef66f47feed476d9032ceeb510eb215f57f9ac1f'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert '4Huawei Technologies' in p(1)
assert 'Across all evaluated models and benchmarks' in p(6)
assert 'SparseLoRA (Khaki et al. 2025) 56.0 37.6 - 69.0 72.0' in p(6)
assert 'Ours 56.0 56.7 50% 68.2 79.5' in p(6)
assert 68.2+.05<69-.05
print('Llama3-8B, MMLU and GSM8K',round(68.2-69,1),79.5-72)

# 补充核查 / Additional checks for the same PDF.
# Public author manuscript https://arxiv.org/pdf/2601.16991v3
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260116991.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='4017c2d33850113d7a2623e4ef66f47feed476d9032ceeb510eb215f57f9ac1f'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'E2(p) −E3(p)' in p(11)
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
