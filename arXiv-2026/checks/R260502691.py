# Public author manuscript https://arxiv.org/pdf/2605.02691v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260502691.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='fbda05b57fe98c22e4f89a8b7717425a5f246cfb4f9cb1f2fd257c7e2dc204af'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'up to 5x improvements' in p(4) and 'optimized time by original time' in p(5)
for name,v in [('megamorphicFilters',.05),('megamorphicMaps',.01)]:
 ratio=float(p(5).split(name+' ')[1].split()[6])
 assert ratio==v and 1/(ratio+.005)>5
 print(name,ratio,1/(ratio+.005))
assert 'long sum = 0L' in p(3) and 'IntStream.of(NN)' in p(3) and '.sum()' in p(3)
assert 40000**2<2**31
s=2*40000**2
assert s-2**32==-1094967296
print(s,s-2**32)
