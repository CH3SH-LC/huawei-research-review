# Proceedings PDF https://proceedings.iclr.cc/paper_files/paper/2026/file/f97eefb5e158cc6f64c7883cf4afc6d3-Paper-Conference.pdf
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'I057.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='7d24b97b5a6c083dc94bb1790a19ef937160f6af36d18a63554a7428fce201f9'
with fitz.open(pdf) as doc:
    assert len(doc)==20
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 5, 6, 7]}
def p(n):return text[n]
assert 'ICLR 2026' in p(1) and 'Huawei' in p(1)
print('I057 PDF verified')
assert 'Total questions 1069' in p(5) and 'one of six' in p(5) and 'plurality consensus' in p(5)
r='10.0 37.0 12.8 10.2 13.5 16.7'.split()
assert all(x+'%' in p(6) for x in r)
weights=list(map(F,r))
e=F('0.05')
choices=[[k for k in range(1070) if abs(F(100*k,1069)-x)<=e] for x in weights]
print(choices)
assert choices==[[107],[395,396],[137],[109],[144],[178,179]]
assert sum(min(a)for a in choices)==1070>1069
row='22.6 13.8 21.9 26.5 25.7 17.4 30.7'
assert 'Spatial Numerical Analysis Mathematical Enumerative Logical Multidisciplinary' in p(7)
assert row in p(7).split('Keye-VL-8B')[1][:90]
overall,*rates=map(F,row.split())
bound=sum((weights[i]-e)*(v-e)for i,v in zip([0,1,3,5,2,4],rates))/100
assert bound==F('22.73165')>overall+e
print('At least 1070 questions. Conditional lower bound for pooled accuracy (%)',float(bound))
