# https://arxiv.org/pdf/2612.30164v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261230164.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='2c2345017d409b8545e9de42148a5ab3237211c3a79335c03434dc14000b1663'
with fitz.open(pdf) as doc:
    assert len(doc)==23
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 11, 12]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R261230164 PDF verified')
assert 'across most categories' in p(11) and 'AR baseline (78.9)' in p(12)
a,b,c=['99.1 81.3 72.3 89.1 41.6 85.9 82.9 79.2','99.4 80.2 71.2 76.7 57.0 97.2 82.5 75.1','98.0 78.7 79.3 88.4 62.5 89.2 82.9 74.7']
for s,n in [(a,3),(b,4)]:
 assert s in p(11) and c in p(11)
 z=[F(x)-F(y)for x,y in zip(c.split(),s.split())]
 assert sum(x>0 for x in z)==n
 print([float(v)for v in z])
