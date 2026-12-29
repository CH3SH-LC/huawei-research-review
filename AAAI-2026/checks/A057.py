from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A057.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='a110ee71c0ceb8163021704fd89ac5d4d3141bf802410dad28b61d4e88466d65'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).split('Abstract')[0].lower()
assert 'Bold indicates improvements after alignment' in p(5)
with fitz.open(pdf) as d:
 spans=[s for b in d[4].get_text('dict',flags=0)['blocks'] for l in b['lines'] for s in l['spans'] if s['bbox'][0]>492 and s['bbox'][1]<331]
 for x,y in [('0.955','0.954'),('0.931','0.930'),('0.915','0.909'),('0.854','0.853'),('0.883','0.881')]:
  u=next(s for s in spans if s['text'].strip()==x)
  v=next(s for s in spans if s['text'].strip()==y)
  assert u['bbox'][1]<v['bbox'][1] and float(x)>float(y)
  assert u['font']!=v['font']
  print(x,u['font'],y,v['font'])
