# https://arxiv.org/pdf/2604.01960v3
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260401960.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='1c0432e3f9db4983ac415dd8ecaa2a7c70a2bebb709e45c244469295ea14b9b4'
with fitz.open(pdf) as doc:
    assert len(doc)==18
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 12]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260401960 PDF verified')
assert 'IVF+RaBitQ+BBC requires about 32 ms' in p(12) and 'IVF+PQ takes around 18 ms' in p(12)
assert '450,067' in p(12) and '223,142' in p(12)
with fitz.open(pdf) as doc:draw=doc[11].get_drawings()
def read(x,color,lo,hi,l,h):
 for a in draw:
  if a['color']!=color or len(a['items'])<3:continue
  for q in a['items']:
   if q[0]!='l':continue
   u,v=q[1:]
   if u.x<=x<=v.x and hi<u.y<lo and v.x-u.x>1:
    y=u.y+(v.y-u.y)*(x-u.x)/(v.x-u.x)
    return l+(h-l)*(lo-y)/(lo-hi)
 raise ValueError((x,color))
red,blue=(1,0,0),(0,0,1)
orange=next(a['color'] for a in draw if a['color'] and a['color'][0]==1 and .64<a['color'][1]<.65 and a['color'][2]==0)
ms=[read(325,c,151.98,98.98,10,70) for c in [red,blue,(.75,0,.75),orange]]
num=[read(463.6,c,233.29,185.37,50,500)for c in [red,blue]]
print(ms,num,1-num[1]/num[0],1-223142/450067)
assert 30<ms[0]<35 and 16<ms[1]<20 and 58<ms[2]<63 and 43<ms[3]<49
assert .34<1-num[1]/num[0]<.42 and 1-223142/450067>.50
