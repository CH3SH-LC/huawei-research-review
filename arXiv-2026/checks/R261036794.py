# https://arxiv.org/pdf/2610.36794v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261036794.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='30da54123c87e782149528a87f75b9978bf6a2136258b73b921e5a59b8788137'
with fitz.open(pdf) as doc:
    assert len(doc)==13
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 2, 3, 4, 6, 12]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261036794 PDF verified')
assert 'Huawei Noah' in p(1) and 'conserving the total amount' in p(2)
assert all(x in p(4) for x in ['(8)','(9)','(10)','clip','Budget preservation','≈1','is conserved'])
assert '0.1, cap' in p(6) and '10.0' in p(6) and '2048' in p(6)
assert '65,536' in p(12) and '2,048' in p(12)
T=65536//2048
M=10
weights=[F(1,2)**10]+[F(1,4)**10]*(T-1)
before=[T*z/sum(weights)for z in weights]
after=[min(x,M)for x in before]
assert sum(before)==T and sum(x>M for x in before)==1
avg=sum(after)/T
assert avg==F(10,32)+F(31,1055)==1-sum(max(x-M,0)for x in before)/T
print('T, pre-clip multipliers, post-clip mean',T,before[:2],avg,float(avg))


with fitz.open(pdf) as doc:
 curve=next(x['items'] for x in doc[2].get_drawings() if 463<x['rect'].x0<465 and x['rect'].width>79 and len(x['items'])==3)
 ys=[curve[0][1].y]+[x[2].y for x in curve]
 vals=[round(38-8*(y-96.784)/(146.863-96.784),1) for y in ys]
 print('Figure 1b',vals)
 assert vals==[37.8,34.4,33.6,29.6] and '34.8% down to 29.6%' in p(3)
assert all(t in p(6) for t in ['33.4 IP-TTT','33.6 Select-TTT','39.55 IP-TTT','38.90 Select-TTT','39.55 to 38.90'])

