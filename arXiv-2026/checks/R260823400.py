# Public author manuscript https://arxiv.org/pdf/2608.23400v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260823400.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='7323f18fe0237ed26fca40c5fa5ab33bb9a2eb1ee55c2f823db6269638ecad96'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert 'average number of interactions per user' in p(11)
rows=re.findall(r'(\w+) ([\d,]+) ([\d,]+) ([\d,]+) ([\d.]+)% ([\d.]+)',p(11))
assert len(rows)==5
for name,u,m,t,s,a in rows:
 users,items,total=[int(x.replace(',','')) for x in (u,m,t)]
 avg=round(total/users,2)
 print(name,avg,a)
 assert (avg!=float(a))==(name=='MovieLens')
 if name=='MovieLens':assert avg==165.80 and round(100*(1-total / users / items),3)==float(s)
