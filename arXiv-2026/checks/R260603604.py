# Public author manuscript https://arxiv.org/pdf/2606.03604v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260603604.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='48e2da3bf43f446c82cc3e992106e29b20bd08f5eab8d00e774e52efd779be15'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert 'reaches 32.8%' in p(5) and 'three equal terciles' in p(12) and 'Table 5 extends' in p(13)
assert 'Full method 32.8 31.6' in p(7)
def rows(text):
 return [[float(t) for t in s.split()] for s in re.findall(r'(?:\d+\.\d+ ){11}\d+\.\d+',text)]
for name in ['Qwen3-VL-8B','InternVL3-8B']:
 a=rows(p(6).split(name+' ',1)[1].split('Table 1:')[0])[:6]
 b=rows(p(14).split(name+' Base ',1)[1].split('Table 5:')[0])[:4]
 assert len(a)==6 and len(b)==4
 for i,j in [(0,0),(3,1),(4,2),(5,3)]:
  x=[a[i][k] for k in [3,9,11]];y=b[j][3::4]
  print(name,i,x,y)
  if i==5 and name=='Qwen3-VL-8B':
   assert all(abs(u-v)>.6 for u,v in zip(x,y))
   assert all(abs(sum(b[j][k:k+3])/3-b[j][k+3])<.005 for k in (0,4,8))
  else:assert x==y
for s in ['Removing it causes the largest single drop','w/o GRPO stage 26.7 (−6.1) 19.9 (−11.7) 81.2 44.2','w/o chain structure 24.2 (−8.6) 17.6 (−14.0) 80.9 42.8']:
 assert s in p(7)
assert all(a<b for a,b in zip([24.2,17.6,80.9,42.8],[26.7,19.9,81.2,44.2]))
