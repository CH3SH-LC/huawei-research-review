# Public author manuscript https://arxiv.org/pdf/2602.07451v3
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260207451.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='087c1a9de5165615eb10bab6ab0397eeab678f7ac5d38d2f51067808598fa27b'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert 'approximately 32%' in p(17) and '40%, 92%, and 66%' in p(17)
assert 'inference time by over 30%' in p(9) and 'over 30% reduction' in p(11)
assert 'Inference time is averaged per episode' in p(18)
with fitz.open(pdf) as d:
 x=next(a['xref'] for a in d[17].get_image_info(xrefs=True) if (a['width'],a['height'])==(1708,1038))
 pm=fitz.Pixmap(d,x)
 # Endpoint ticks identified visually. Confirm vertical grid/axis lines within two pixels.
 for u in [165,459,752,1045,1339,1633]:assert min(pm.pixel(t,810)[0] for t in range(u-2,u+3))<250
 def center(a,b,y,black=False):
  z=[]
  for i in range(a,b):
   for j in range(y-29,y+30):
    c=pm.pixel(i,j)[:3]
    if min(c)<115 and (black or max(c)-min(c)>56):z.append(i)
  assert 250<len(z)<450
  return sum(z)/len(z)
 def secs(x):return 1000+(x-165)*2500/(1633-165)
 dllm=center(170,210,566)
 for name,u in [('AR',center(376,425,566,True)),('AR BON',center(434,480,208)),('Beam',center(759,829,374)),('ToT',center(1307,1373,208))]:
  ratio=secs(dllm)/secs(u)
  lo=1-secs(dllm+12)/secs(u-12)
  hi=1-secs(dllm-12)/secs(u+12)
  print(name,secs(dllm),secs(u),'time saved',1-ratio,lo,hi,'speed gain',1/ratio-1)
  if name=='AR':assert hi<.30 and 1/ratio-1>.30
  if name=='Beam':assert hi<.52
  if name=='AR BON':assert hi<.35
  if name=='ToT':assert abs(1-ratio-.66)<.01
assert '(a) Backtracking comparison' in p(11)
assert 'Figure 3: (a) Accuracy-efficiency trade-off.' in p(11)
assert 'Figure 3(a) reports three turn-level structural metrics' in p(11)
assert 'Figure 4: Accuracy-efficiency trade-off.' in p(18)
