# https://arxiv.org/pdf/2603.15627v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260315627.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='b74007d74748dbfb0e35e40d30c0ffcffdc61df6a68d49b76e58eb5a31efd31b'
with fitz.open(pdf) as doc:
    assert len(doc)==5
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 2, 4]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260315627 PDF verified')
assert '67% to 90% of the simulation accuracy' in p(2)
assert 'Physics Accuracy: we compute the mean L1 norm loss' in p(4)
assert 'decreased accuracy of physical' in p(4)
for a,b,c,v in [('5.6','572','577.6','90.2'),('10.3','788','798.3','73.6'),('18.9','1463','1481.9','67.1')]:
    assert f'{a} {b} {c}' in p(4) and v in p(4)
    assert F(a)+F(b)==F(c)
reference=[1,3]
error=[F(1,5),F(1,5)]
pooled=100*(1-sum(error)/sum(reference))
per_time=100*(1-sum(e/r for e,r in zip(error,reference))/2)
assert pooled==90 and per_time==F(260,3)
print('Illustrative mean L1',float(sum(error)/2),'scores',float(pooled),float(per_time))
