# https://arxiv.org/pdf/2611.18641v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261118641.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='3549ceb65f6c13f81da6d151ef7999614b410d55c84e80cfeab80f49ba68da6c'
with fitz.open(pdf) as doc:
    assert len(doc)==11
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 3, 4, 5, 6, 7, 8]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261118641 PDF verified')
assert '24.0 for E2M1' in p(4) and '(16.0, 8.0)' in p(4)
assert '4.0, 6.0}' in p(4) and 'S3P2' in p(8) and 'x-bit integer part' in p(8)
assert 'unquantized FP16 reference' in p(5) and 'unquantized BF16 reference' in p(6)
values=[0,F(1,2),1,F(3,2),2,3,4,6]
peak=24
scale=F(peak,24)
m=int(peak/scale>=16)
f=int(peak/(scale*2**m)>=8)
q=peak/(scale*2**(m+f))
limit=8-F(1,4)
assert q in values and q*2**f==12>limit
assert all(x*2**j/2<=limit and (2*x*2**j)%1==0 for x in values for j in (0,1))
print('Fine shift, S3P2 maximum',q*2**f,float(limit))
