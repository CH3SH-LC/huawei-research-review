# Public author manuscript https://arxiv.org/pdf/2605.27309v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260527309.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='eb17fcd571d10337fd20377fa065e2e6294479e10e6b957023d64b1553b3703a'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1)

from math import exp
from fractions import Fraction as F
assert 'Ulatency(d) = 1 − 1 1−e7−70(d−X)' in p(3)
assert 'utility of 0.8 for latency' in p(3)
for x in [F(1),F(11,10)]:
 d=x+F(1,10)
 assert 1-exp(7-70*(d-x))==0
 print(float(x),float(d),'zero denominator')
for d in (1.03,1.12):
 u=1-1/(1-exp(7-70*(d-1)))
 assert not 0<=u<=1
 print(d,u)
