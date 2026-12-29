# Public author manuscript https://arxiv.org/pdf/2603.00409v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260300409.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='17c803c0daeb54a39855e2d767bf92b15528e12acc75b93da12b62031a553b66'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

s=p(9)
a,b=s.split('Training Data Task # QA Pairs Datasets ')
assert 'Object Counting' in a and '14 fine-grained subtasks' in b
table=b.split('Fig. 6:')[0]
assert 'Object Counting' not in table
v=[(int(a.replace(',','')),float(t)) for a,t in re.findall(r'([\d,]+) \(([\d.]+)%\)',table)]
assert len(v)==17
groups=[];subs=[]
for start,size in [(0,3),(4,2),(7,5),(13,3)]:
 part=v[start+1:start+1+size]
 assert sum(x for x,y in part)==v[start][0]
 groups.append(v[start][0]);subs.extend(part)
assert sum(groups)==5798834 and len(subs)==13
bad=[(x,y,100*x/sum(groups)) for x,y in subs if abs(y-100*x/sum(groups))>.005]
print(groups,bad)
assert [a for a,b,c in bad]==[88700,574439,79553]
