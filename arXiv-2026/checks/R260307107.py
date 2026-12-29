# Public author manuscript https://arxiv.org/pdf/2603.07107v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260307107.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='e2c66c908135026fd72812249e3dc2ae2cadcea4d12b8204004a7f157dfa6d02'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'R(N+M)×dx' in p(6) and 'Rdx×dx' in p(6)
assert 'Softmax((XlW l Q)(XlW l K))' in p(6)
assert 'Al(XlW l V )' in p(6)
q=k=(3,2)
assert q[1]!=k[0] and q[1]==k[1]
print(q,k,'after transposing K',(q[0],k[0]))
