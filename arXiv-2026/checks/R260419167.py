# Public author manuscript https://arxiv.org/pdf/2604.19167v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260419167.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='87faaa28434eed9e10b05f803dcac6f875799a03c1656e8bc3b7ecdea6ea967a'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

s=p(13)
for t in ('16-bit format','1-bit format','group size is 128','16+1','0.148'):assert t in s
v=(16+1)/128
assert round(v,3)==.133
print(v,.148*128,.148-v)
