# https://arxiv.org/pdf/2604.01769v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260401769.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='020c22bfd542616b27eed3475f7580346d0c57f06b7062e91e061bf648913e1a'
with fitz.open(pdf) as doc:
    assert len(doc)==5
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 4]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260401769 PDF verified')
s=p(4).replace('ﬀ','ff')
assert '4Ld2 from projections' in s and '2Lddff' in s and 'dominates the overall complexity' in s
assert 'model size and FFN size are both set to 512' in s
d=ff=512
assert 4*d*d==2*(2*d*ff)
for L in (1,512,1024):
 share=F(2*L*d*ff,4*L*d*d+2*L*L*d+2*L*d*ff)
 assert share==F(d,3*d+L)<F(1,3)
 print(L,share)
