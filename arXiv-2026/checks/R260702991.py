# https://arxiv.org/pdf/2607.02991v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260702991.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='21731c574bff9a730b64ca090c0b30588e2e6571e3a62b724d547f7357d3bb9d'
with fitz.open(pdf) as doc:
    assert len(doc)==19
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 10, 11]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260702991 PDF verified')
assert 'one of four mutually exclusive outcomes' in p(10)
for s,v in [('8.8 6.1 34.8 44.2',939),('13.4 16.8 30.6 39.2',1000)]:
 assert s in p(11) and sum(map(F,s.split()))==F(v,10)
 print(v/10)
assert 1000-939>4*.5
