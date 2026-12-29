# Public author manuscript https://arxiv.org/pdf/2601.20326v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260120326.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='572b339c151733538265a524b6c0e3b0d999c404120c2dc826bbb8d90256de8a'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'ICLR 2026' in p(1)
assert 'layers, heads, and token positions via mean pooling' in p(8)
assert 'across all heads, summing over selected token positions' in p(9)
assert 'Concatenate Sum over selected tokens Average' in p(15)
values=((1,3),(5,7))
joint=sum(map(sum,values))/4
separate=tuple(map(sum,values))
assert joint==4 and separate==(4,12)
print('Joint mean',joint,'per-head sum',separate)
