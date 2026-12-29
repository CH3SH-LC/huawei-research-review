# https://arxiv.org/pdf/2608.28352v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260828352.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='3432f6134041f22e77dbb2531101c8b96bb3e11be32a04a91e7e14cdce51420a'
with fitz.open(pdf) as doc:
    assert len(doc)==13
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 5, 7]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260828352 PDF verified')
assert 'reduced connections by an exponential factor' in p(1)
assert all(t in p(5) for t in ['logical connection','𝑛× 𝑘× 𝑗','𝑚× 𝑗× 𝑘','𝑛sender DNs','𝑚receiver DNs'])
for j,k in [(2,2),(4,4),(8,8),(2,5)]:
 assert F(3*j*k,3)==F(7*j*k,7)==j*k
 print(j,k,j*k)
