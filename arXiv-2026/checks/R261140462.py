# Public author manuscript https://arxiv.org/pdf/2611.40462v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261140462.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='937fcca3976bc94cc00a67ec936e0328c9241f33362b47a48868fb9a423f639d'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

s='0.89 0.78 0.98 0.39 0.37 0.50 0.64 0.17 0.95'
assert s in p(6) and 'Ove. shows the strongest correlation with Avg' in p(7)
v=list(map(float,s.split()))
assert max(v)==v[2] and v[2]-.005>v[-1]+.005
print('Peak column',v.index(max(v))+1,'NJud. minus Ove.',round(v[2]-v[-1],2))
