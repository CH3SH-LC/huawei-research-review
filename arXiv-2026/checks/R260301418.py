# Public author manuscript https://arxiv.org/pdf/2603.01418v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260301418.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='64dadd1f9b52697ee05801a2b1823a7757775124c8d366e476427c79aed08f4d'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'vθ(xt, t)' in p(4) and 'vθ(xt −t)' in p(4) and 'vθ(xt, t, c)' in p(4)
pairs=[(1,.25),(1.5,.75)]
assert len({x-t for x,t in pairs})==1 and len({t for x,t in pairs})==2
print([(x,t,x-t) for x,t in pairs])
