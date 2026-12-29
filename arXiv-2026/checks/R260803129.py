# Public author manuscript https://arxiv.org/pdf/2608.03129v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260803129.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='ab1fecfc2d6deb5fee61e8fdde0f5a52ac9cc3f23f98c1b985ee0ec9b6895f95'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'top two methods across all tasks' in p(19)
t=p(18).split('Table 8:')[1]
assert 'CVRP (↓)' in t
x=list(map(float,re.findall(r'\d+\.\d+',t)))
assert len(x)==24
ranks=[1+sum((y-x[-4+i])*sign<0 for y in x[i::4]) for i,sign in enumerate((1,1,1,-1))]
assert ranks==[3,2,1,2]
print('Ranks',ranks)
