# Public author manuscript https://arxiv.org/pdf/2606.09278v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260609278.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='0b97659c701ea3ce52e14f200ee7adec32a4f6136f6419c583695de6df3acd75'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'P must strictly reside within the triangle' in p(18)
assert 'x0 = np.array([3.0, 4.0, 1.0, 1.0])' in p(19)
for i in (1,2,3):assert f'if cp{i} > 0: loss += cp{i}**2 * 1000.0' in p(19)
vertices=[(0,3),(0,0),(4,0)]
x,y=1,1
cp=[(c-a)*(y-b)-(d-b)*(x-a) for (a,b),(c,d) in zip(vertices,vertices[1:]+vertices[:1])]
assert cp==[3,4,5] and x==y==(12-3*x-4*y)/5==1
penalty=1000*sum(v*v for v in cp if v>0)
assert penalty==50000
print(cp,penalty)
