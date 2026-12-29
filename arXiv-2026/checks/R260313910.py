# Public author manuscript https://arxiv.org/pdf/2603.13910v2
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260313910.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='8b12f803ed573877c9e8dbdbde447b45bca99124110541cd3a0779c41e037ccc'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'Huawei Technologies, Switzerland' in p(1)
assert 'R = {2, 4, 8, 16}' in p(27)
rows=re.findall(r'(\d+) \[([0-9., ]+)\] (\d+\.\d+) (\d+\.\d+)',p(27).split('Candidates for θcs Selected')[1])
assert len(rows)==5
from decimal import Decimal as D
best=[]
for r,(_,values,x,loss) in zip([2,4,8,16],rows):
 assert D(x) in list(map(D,values.split(', ')))
 best.append((D(loss),D(x)))
 half=D('0.8')/r
 center=min(best)[1]
 print(r,center,(center-half,center+half))
assert center==D('1.30') and center-half==D(rows[4][2])==D('1.25')
assert D(rows[4][3])<min(best)[0]
