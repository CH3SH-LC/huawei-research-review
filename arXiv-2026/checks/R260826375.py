# Public author manuscript https://arxiv.org/pdf/2608.26375v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260826375.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='7de94a669355ef3f8058ecaeac9d79aa51329b00b8bff4fad5ae02d65ca4f562'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert '#cols Total columns generated.' in p(28)
assert '#mod Number of active columns' in p(28)
assert 'consistently smaller than the total number of generated columns' in p(29)
pat=r'(?<!\S)(5|10|15) ([35]) (\d+) (\d+) (\d+) [\d.]+ [\d.]+ [\d.]+ -?[\d.]+e[+-]\d+ (\d+) '
rows=re.findall(pat,p(28)+' '+p(29))
diff=[int(m)-int(c) for d,paths,it,c,r,m in rows]
print('Table A2:',len(diff),'rows, active greater:',sum(x>0 for x in diff),'equal:',diff.count(0))
assert len(diff)==41 and sum(x>0 for x in diff)==10 and diff.count(0)==2
assert 'polska 5 3 211 115 128 5319.47 55888.30 61212.43 4.91e-03 282' in p(29)
assert '10 3 142 65 58 9850.20 151503.00 161356.94 7.31e-02 175' in p(29)
assert 'min MLU (14)' in p(18) and '≤cij MLU' in p(18) and 'f d p ≥0' in p(18)
assert 'the LP becomes unbounded' in p(29)
# For any positive capacity c, nonnegative load implies MLU >= load/c >= 0.
from fractions import Fraction as F
c=1
load=400
assert F(load,c)==400
print('One link, one path, load 400, capacity 1. Minimum MLU:',F(load,c))


assert 'outperform the baseline at every scale' in p(14)
with fitz.open(pdf) as doc:
 pg=doc[13]
 lines=pg.get_drawings()
 ticks=[q['rect'].y0 for q in lines if 356<q['rect'].y0<357 and q['rect'].width>225 and q['rect'].height<.1]
 assert len(ticks)==1
 assert '30' in pg.get_text(clip=fitz.Rect(187,350,204,363))
 ys={}
 for q in lines:
  box=q['rect']
  if 214<box.x0<215 and 424<box.x1<425 and 250<box.y0<270:
   r,g,b=q['color']
   key='black' if max(r,g,b)<.25 else 'blue' if b>max(r,g) else 'red' if r>g else 'green'
   ys[key]=q['items'][0][1].y
 assert ys['black']<ticks[0]<min(ys['red'],ys['blue'])
 print('Figure 5, 30% tick and y coordinates at n=10',ticks,ys)
