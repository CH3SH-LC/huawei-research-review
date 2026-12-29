# Public author manuscript https://arxiv.org/pdf/2604.20225v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260420225.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='425d8802b0361197307b89ae100430dafea9bcda353943b1466f915027a49805'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'Yilun Liu1' in p(1) and '1 Huawei, China' in p(1)
table=p(17).split('Table 5:')[0]
assert 'Top-10 Frequent Tags' in table
rows=re.split(r'0\.\d{4} ',table)[1:]
counts=[1+t.count(',') for t in rows]
assert counts==[8,8,8,7,8,8,9,9,8,8]
print(rows[3],counts,sum(counts))
