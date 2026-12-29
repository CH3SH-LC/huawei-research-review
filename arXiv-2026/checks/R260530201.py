# Public author manuscript https://arxiv.org/pdf/2605.30201v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260530201.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='636b946c4135bd96dde8b86336aec38bfad41ee50e3e263ecabd89358f723f53'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1)

assert 'Ri −mean(R) std(R)' in p(3)
assert 'remove the standard deviation' in p(4)
assert 'objective is identical to Eq. (10)' in p(5)
assert 'N-HPO isolates' in p(8) and 'differences between N-HPO and GRPO' in p(15)
# Coordinates: divide by reward SD, hysteretic weight, mean length.
a=(1,0,0)
b=(0,1,1)
for middle in [(0,1,0),(1,1,0)]:
 distances=[sum(x!=y for x,y in zip(row,middle)) for row in [a,b]]
 assert max(distances)>1
 print(middle,distances)
