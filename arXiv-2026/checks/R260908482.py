# https://arxiv.org/pdf/2609.08482v6
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260908482.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='92f26b9442ff34f835d485551cc47b78a524403ee1a91ec58a1a942a880dbc87'
with fitz.open(pdf) as doc:
    assert len(doc)==34
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 9, 10]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260908482 PDF verified')
assert all(v in p(10) for v in ['negative R2','25–40% relative gap','0.37–0.48','0.80'])
assert 'mechanical azimuth, mechanical tilt, transmit power' in p(9)
with fitz.open(pdf) as doc:
    draw=doc[8].get_drawings()
grid=sorted({round(a['rect'].x0,3) for a in draw if 413<a['rect'].y0<414 and 416<a['rect'].x0<510 and a['rect'].width<.01 and 25<a['rect'].height<26})
assert len(grid)==7
zero,half=grid[3],grid[5]
dots=[]
for a in draw:
    r=a['rect']
    if 405<r.x0<520 and 414<r.y0<564 and 3<r.width<4 and 3<r.height<4 and a.get('fill'):
        dots.append((r.y0,r.x0,r.x1,a['fill']))
dots.sort()
assert len(dots)==20
def value(i):
    _,a,b,c=dots[i]
    return .5*((a+b)/2-zero)/(half-zero)
for i in (2,6):
    assert dots[i][3][0]>.8 and dots[i][3][2]<.1
assert dots[2][1]>zero>dots[6][2]
assert (value(0)-value(1))/value(0)<.25
assert (.795-.485)/.485>.63
print('XGBoost',value(2),value(6),'azimuth ChaRT and TabPFN',value(0),value(1),'power relative gap',(.80-.48)/.48)
