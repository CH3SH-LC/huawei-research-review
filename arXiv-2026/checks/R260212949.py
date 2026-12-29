# Public author manuscript https://arxiv.org/pdf/2602.12949v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260212949.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='2cfbadf53aa30ecf81a0f5605cb566a040ad9c32b410111dd663f18b5dda864a'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert 'at least 10x' in p(1) and 'In all tested scenes' in p(6)
with fitz.open(pdf) as d:
 paths=[q['rect'] for q in d[12].get_drawings()]
ticks=[r.y0 for r in paths if 351<r.x0<353 and 353<r.x1<354 and 267<r.y0<386]
top,low=min(ticks),max(ticks)
assert abs(top-288.302)<.01 and abs(low-376.137)<.01
curves=sorted([r for r in paths if 356<r.x0<376 and 498<r.x1<516 and 268<r.y0<380 and r.height>20],key=lambda r:r.y0)
assert len(curves)==3
def error(y):return .1*5**((top-y)/(low-top))
hi,rt,lo=error(curves[0].y0),error(curves[1].y0),error(curves[2].y1)
assert hi>=rt and hi/lo<8
print(hi,rt,lo,hi/lo)
