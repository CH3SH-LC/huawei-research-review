# Public author manuscript https://arxiv.org/pdf/2607.21435v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260721435.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='dfe9882c3842eff1da5112aa927462d5784f115272e23b2abe653554320dfb3f'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert 'training of a DGC method' in p(13) and 'overall runtime' in p(13)
assert 'undirected and unweighted simple graph' in p(4) and 'numbers of nodes, edges' in p(10)
assert 'PPI 3852 37841 N/A 1 593 12' in p(11)
print('degree',2*37841/3852)
for s in ['228.45 N/A 248.42 2.87','595.90 N/A 605.01 73.33','798.82 N/A 828.59 29.58']:
 assert any(s in part.split('MAGI')[0] for part in p(14).split('S3GC')[1:])
 t,_,v,_=s.split()
 assert float(v)>float(t)+.01
 print(s,round(float(v)-float(t),2))
