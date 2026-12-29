# https://arxiv.org/pdf/2610.38743v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261038743.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='f79fbd68f4570a94ff9302f282a30b286bdff1d661b561c53d96fff0241b8eaa'
with fitz.open(pdf) as doc:
    assert len(doc)==36
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 20]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261038743 PDF verified')
t=p(20)
assert 'Cost ratiod at S = 1 1745× Cost ratioc at S = 128 1198×' in t
assert all(v in t for v in ['0.00279 0.00280','760.8 0.4343','0.0286 0.00157','c The two arms','d Common-pipeline total'])
r=(760.8+128*.0286+.00279)/(.4343+128*.00157+.00280)
assert round(r)==1198
print('total ratio',r,'shared stage only',.00279/.00280)
