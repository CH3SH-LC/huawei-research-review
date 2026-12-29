# https://arxiv.org/pdf/2610.33851v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261033851.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='cae4e43a550e92d0524ca7ed6da14c741e6cc66ebf8381d7ff0828656c96e65d'
with fitz.open(pdf) as doc:
    assert len(doc)==12
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 7, 8, 9]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261033851 PDF verified')
assert 'average score across three independent runs' in p(7) and 'paired binary outcomes' in p(7)
assert '500 human-screened Python issues' in p(8)
assert '62.00% to 66.97%' in p(8) and '+4.97' in p(8) and '+4.97' in p(9)
valid={round(F(100*k,1500),2) for k in range(1501)}
assert F('62') in valid and F('66.97') not in valid and F('4.97') not in valid
for k in (930,1004,1005):
 v=F(100*k,1500)
 print(k,float(v),float(round(v-62,2)))
