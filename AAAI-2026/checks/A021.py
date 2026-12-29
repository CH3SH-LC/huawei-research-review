from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A021.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='9c17a3adda940cdb7ac1aec95afac4f0a954cca8b837e418dc99011ae7fbe21f'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1).split('Abstract')[0]
from math import log
assert 'returns 1 for feasible solutions' in p(2) and 'µ > 0' in p(2)
# The embedded font maps the minus sign to a double arrow. See the original page images.
assert p(4).count('↔max(0,')==2 and p(4).count('log(↔g(x, t; G))')==2
for arg in [-1,0]:
 try:log(arg)
 except ValueError:print('undefined real log',arg)
 else:raise AssertionError
assert -log(2)<-log(1)
