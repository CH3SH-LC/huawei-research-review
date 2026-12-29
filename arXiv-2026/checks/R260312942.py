# Public author manuscript https://arxiv.org/pdf/2603.12942v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260312942.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='6fc134eb086b08a2ced09f69c1cf5e09324e29fcfd46dfe7df55e8fe1b84d80c'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert '50 trials' in p(12) and 'MemoryVLA [45] and π0.5 [22] (8% and 11%, respectively)' in p(12)
assert '82.5%' in p(12)
# Manual transcription of labels above bars in the original raster, Fig. 4, top to bottom.
with fitz.open(pdf) as d:
 x=next(a['xref'] for a in d[11].get_image_info(xrefs=True) if (a['width'],a['height'])==(2300,1373))
 pm=fitz.Pixmap(d,x)
 for name,data,u,col in [('MemoryVLA',[2,2,0,40],1875,(102,39,158)),('pi0.5',[0,6,0,26],2054,(245,124,0)),('ReMem-VLA',[86,72,90,82],2176,(255,111,111))]:
  print(name,data,sum(data)/4)
  for i,(low,high) in enumerate([(82,289),(391,614),(731,942),(1045,1260)]):
   pixels=sum(pm.pixel(u,y)[:3]==col for y in range(low,high))
   assert abs(pixels-1.8*data[i])<8
assert [sum(t)/4 for t in [[2,2,0,40],[0,6,0,26],[86,72,90,82]]]==[11,8,82.5]
