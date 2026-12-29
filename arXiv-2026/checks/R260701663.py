# https://arxiv.org/pdf/2607.01663v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260701663.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='f0fc15aaf08805d496d8527fdbb30c85a19d0be097f7e7991e32654a5378bfc3'
with fitz.open(pdf) as doc:
    assert len(doc)==23
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 13, 14]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260701663 PDF verified')
assert 'Panoramic expansion alone already recovers most of this gap' in p(13)
assert all(t in p(14) for t in ['0.377 14.25','0.358 15.08','0.323 16.72'])
part,total=1508-1425,1672-1425
assert (part+1)/(total-1)<.5
print(part/100,total/100,part/total)
