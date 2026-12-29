# Public author manuscript https://arxiv.org/pdf/2605.29303v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260529303.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='a4f5dc9f4f3babe63a065617457a551a0f76900450d5ec8e419a2343188facec'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert '⌈ρ · |T|⌉' in p(4) and 'M = MKL ∪MH' in p(4)
assert 'Union masked token set: M ←MH ∪MKL' in p(5)
s=p(16)
assert 'adopt ρ = 0.2' in s and 'uniformly drops 10%' in s
assert 'selection criterion, not merely' in s
for name in ('0.2','EKSFT (Ours)'):assert name+' 45.7 73.3 33.4 60.0 68.9 90.4' in s
from math import ceil
k=ceil(100/5)
print('For 100 valid tokens, CE supervision: random',100-10,'EKSFT range',100-2*k,100-k)
assert 100-k<90
