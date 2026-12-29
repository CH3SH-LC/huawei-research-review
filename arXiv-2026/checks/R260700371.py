# Public author manuscript https://arxiv.org/pdf/2607.00371v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260700371.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='39ce8caaf8e6592db261fb2b98835c89571364bef5ecfb0ff0e97f5a6bf73ade'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1)

def s(n):return p(n).replace(' ','')
assert r'=\sum_{k=1}^{K}p(r_k' in s(4)
assert r'y_i=\sum_{j=1}^{m}G_{i,j}E_j' in s(5)
assert r'topK(\{S_{i,j}\}_{j=1}^{M},m)' in s(6)
assert r'M\sum_{j=1}^{m}' in s(7)
assert .8+.8>1
g=[0,.8]
assert sum(g[:1])==0<sum(g)
print(.8+.8,.8*.8,'gate weights',sum(g[:1]),sum(g))
