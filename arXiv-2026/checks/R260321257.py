# https://arxiv.org/pdf/2603.21257v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260321257.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='ffefce3d20de46b22b865e52b6d1bfa01a844479843460cc61a843e0bf1eb404'
with fitz.open(pdf) as doc:
    assert len(doc)==8
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 2, 6]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260321257 PDF verified')
assert 'up to 61.67%' in p(1) and '61.67%' in p(2) and '61.67%' in p(6)
assert '1.2' in p(6) and 'ICL' in p(6)
with fitz.open(pdf) as doc:paths=doc[5].get_drawings()
grid=sorted({round(x['rect'].y0,2)for x in paths if 73<x['rect'].width<75 and x['rect'].height<.01 and x['rect'].x1<185 and x['rect'].y0<241})
curves=[x for x in paths if 65<x['rect'].width<68 and x['rect'].x1<270 and len(x['items'])==5 and x['items'][0][0]=='l']
assert len(grid)==12 and len(curves)==18
gaps=[]
for k in range(0,18,3):
 _,y100,y50,_=grid[4*(k//6):4*(k//6+1)]
 a,b=curves[k],curves[k+2]
 assert a['color'][2]>a['color'][0] and b['color'][1]>b['color'][0]
 pts=[obj['items'][2][2] for obj in (a,b)]
 assert all(min(abs(pt.x-x)for x in [153.2,234])<.2 for pt in pts)
 v,z=[100-50*(pt.y-y100)/(y50-y100)for pt in pts]
 gaps.append(z-v)
 print('baseline, CALVO, point delta',*(round(val,2)for val in [v,z,z-v]))
assert abs(gaps[0]-61.67)<.1 and abs(gaps[3]-86.67)<.1
