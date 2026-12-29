from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A044.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='d7591fec1910f31f15c3f9b26d0c3367aeb99c3ad2f73a1bf2a1ce5778c4faab'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).split('Abstract')[0].lower()
t=p(5).split('Model: Qwen2.5-7B')[1]
assert '22.5 22.0 21.8 21.9' in t and 'average performance across the 1%, 3%, and 5%' in t
assert sum([22.5,22,21.8])/3-21.9>.1
b=list(map(float,t.split('Full ')[1].split()[:6]))
r=list(map(float,t.split('DSIR* ')[1].split(' +2.61%')[0].split()))
assert len(r)==24
for a in [r[3::4],[sum(r[j:j+3])/3 for j in range(0,24,4)]]:
 for h in (0,.05):
  gain=sum((x+h)/(y-h)-1 for x,y in zip(a,b))*100/6
  assert gain<2.605
  print(gain)
