# Generative Data Transformation: From Mixed to Unified Data
# https://arxiv.org/pdf/2602.22743v2
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'W06.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='6a26adb7c5e7ebf9a4daea2fed701725b37deff3877479ba92ff1d3919ca2da6'
with fitz.open(p) as pdf:
 assert len(pdf)==10
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 6]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert 'leave-one-out' in page(6) and 'reserved for testing' in page(6)
a=(1-1/math.log2(11))/.9
b=2-2/math.log2(3)
def gap(h,n,m):return max(a*m+(1-a)*h-n,n-b*m-(1-b)*h)
assert max([gap(0,0,0)]+[gap(1,1/math.log2(r+1),1/r) for r in range(1,11)])<1e-12
s=page(6)
rows=list(re.finditer(r'(?:0\.\d{4} ){11}0\.\d{4}',s))
assert len(rows)==24
bad=[]
for i,row in enumerate(rows):
 vals=list(map(float,row[0].split()))
 model=s[:row.start()].split()[-1]
 for j in [0,6]:
  d=gap(*vals[j:j+6:2])
  if d>.00010001:
   bad.append((model,['Books','Electronics','Sports','Tools'][2*(i//12)+j//6],d))
for r in bad:print(r)
assert len(bad)==12 and min(t[2] for t in bad)>.0016
assert {t[0] for t in bad}=={'ABXI','SyNCRec','CGRec'}

