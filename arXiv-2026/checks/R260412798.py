# https://arxiv.org/pdf/2604.12798v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260412798.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='4b57189b82faa77bc582752d5da97a245050ea5fd868ad0486d1889eea75158f'
with fitz.open(pdf) as doc:
    assert len(doc)==19
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 5, 6]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260412798 PDF verified')
assert 'in the tail do' in p(5) and 'previous iteration index' in p(5) and 'Final normalization' in p(5)
assert 'excluding repeated i in the tail' in p(6)
def avg(visits):
 return F(sum(x!=1 for x in visits),len(visits))
def order(i):
 return [1,i]+[j for j in [2,3]if j!=i]
assert avg([1,2,3])==F(2,3)
assert avg(order(1))==avg(order(3)[:2])==F(1,2)
print('Visits',order(1),order(3),'averages 2/3 vs 1/2')
