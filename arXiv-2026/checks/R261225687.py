# Public author manuscript https://arxiv.org/pdf/2612.25687v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261225687.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='a84138a158ce0fca5216703a6bd5a4e6e984c19fbd5af2d1a71c16aa7a2087fa'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert 'approximately 160 tokens' in p(3) and 'Avg. context tokens' in p(4)
assert all(s in p(6) for s in ['2,816 distractors','450k tokens','0.59 vs. 0.83','0.09 vs. 0.78'])
with fitz.open(pdf) as d:
 pg=d[3]
 ticks={s:(a+c)/2 for a,b,c,h,s,*_ in pg.get_text('words') if a>349 and 155<b<157}
 lines=[g['items'] for g in pg.get_drawings() if g['type']=='s' and g['color'] and g['color'][0]==0 and 486<g['rect'].x1<491 and g['rect'].y0<156]
 assert len(lines)==2
 values=[]
 for curve in lines:
  end=curve[-1][-1]
  k=486*(end.x-ticks['0'])/(ticks['486k']-ticks['0'])
  recall=(153-end.y)/(153-83)
  values.append(recall)
  print(ticks,end,k,recall)
  assert 533<k<536
 assert all(abs(a-b)<.01 for a,b in zip(sorted(values),[.09,.59]))
 print('text estimate',2817*160)
