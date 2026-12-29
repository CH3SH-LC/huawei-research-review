# Public author manuscript https://arxiv.org/pdf/2608.07088v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260807088.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='8af7f741314089ef6d14d260f6e0a4f520bf87dff6f042f8e2104e3c7fa0d592'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'Xinghao Chen3' in p(1)
assert 'normalize each benchmark score by the corresponding unpruned result' in p(5)
den=re.findall(r'Vanilla ([0-9. ]+)100.0%',p(4))
rows=re.findall(r'RoRA \(Ours\) ([0-9. ]+)%',p(4))
assert len(den)==2 and len(rows)==4
for j,row in enumerate(rows):
 b=list(map(float,den[int(j==3)].split()))
 *x,published=map(float,row.split())
 assert len(b)==len(x)==9
 avg=sum(y/v for y,v in zip(x,b))*100/9
 upper=sum((y+.05)/(v-(.5 if k==3 else .05)) for k,(y,v) in enumerate(zip(x,b)))*100/9
 assert upper<published-.05
 print([192,128,64,320][j],avg,upper,published)
