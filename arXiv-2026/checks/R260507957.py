# https://arxiv.org/pdf/2605.07957v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260507957.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='92fad4bc552801b83c142ff506d154721d61cff131118eab3cbc2cb015483bd5'
with fitz.open(pdf) as doc:
    assert len(doc)==40
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 19, 20, 23, 25, 30]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260507957 PDF verified')
assert '0, otherwise.' in p(19) and 'Mean Reciprocal Rank' in p(19)
assert '44.1 54.2 23.9 30.7 44.1 54.2 45.8 55.9 45.8 55.9' in p(20)
for j in [23,25,30]:assert '54.2' in p(j) and '55.9' in p(j)
for hit in [0,1]:
 rr=F(1,1) if hit else F(0)
 assert rr==hit
a,b,c,d=map(F,'44.1 54.2 45.8 55.9'.split())
assert c-a==d-b==F('1.7') and b-a==d-c==F('10.1')
print('Hit@1 = MRR@1 required, gap:',float(c-a))
