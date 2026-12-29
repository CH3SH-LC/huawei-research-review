# Public author manuscript https://arxiv.org/pdf/2606.29982v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260629982.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='8666f3e1dfb0605f2daaf6963b63d42229a8dd610b24165a9f005c4b71af2916'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

for batch in (1,4,8,16):
 a,b=p(7).split('Batch Size = '+str(batch)+' ',1)[1].split('Gain vs. Baseline / / ',1)
 base,_,v,_,u,_,z,_=map(float,a.split())
 pct=[float(t) for t in re.findall(r'([\d.]+)%↓',b)[:6]]
 def bounds(x):return 100*(1-(x+.0005)/(base-.0005)),100*(1-(x-.0005)/(base+.0005))
 assert bounds(v)[1]<pct[0]-.005 and abs(100*(base-v)/v-pct[0])<=.005
 for x,g in [(u,pct[2]),(z,pct[4])]:
  l,h=bounds(x)
  assert l-.005<=g<=h+.005
 print(batch,pct[0],100*(base-v)/base,bounds(v))
