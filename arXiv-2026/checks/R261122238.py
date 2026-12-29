# https://arxiv.org/pdf/2611.22238v2
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261122238.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='fb3baeb05918113ccb88e4d0e20002e9ed91a65b68ac30ddad69b79aee77c73d'
with fitz.open(pdf) as doc:
    assert len(doc)==28
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 2, 10, 11]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261122238 PDF verified')
assert 'outperforms MAR' in p(2) and '+3.8 pp' in p(2)
assert 'from 62.8% to 66.7%' in p(10) and '+25.5% to +33.2%' in p(10)
assert all(x in p(11) for x in ['(78) XR (base) 62.8%', 'KFET-1 66.7% (+3.8)','MAR 60.3%'])
counts=[[n for n in range(79) if abs(F(n*100,78)-F(y))<=F(1,20)] for y in ['62.8','66.7','60.3']]
assert counts==[[49],[52],[47]]
print('KFET-1 vs XR, MAR in pp:',300/78,500/78)
cost=['25.5','31.6','26.6','33.2','22.2','17.1']
assert ' '.join('+'+v+'%‡' for v in cost) in p(11).split('E5_KFET')[1]
print('cost range %',min(map(float,cost)),max(map(float,cost)))
