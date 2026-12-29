# https://arxiv.org/pdf/2607.20467v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260720467.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='5669a727066fb8ed032483134ae79a7363762aa482765afec38efd4593f01fd7'
with fitz.open(pdf) as doc:
    assert len(doc)==23
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 7, 8, 20, 21]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260720467 PDF verified')
assert 'τcommit = 0.70 and τdraft = 0.98' in p(7) and 'τc at 0.70 and τd at 0.98' in p(20)
assert '54.27 TPS' in p(8) and '80.74% to 79.98%' in p(8) and 'maximun window lehgth' in p(8)
assert 'LLaDA-1.5 80.59 80.74 80.29 80.21' in p(21) and 'LLaDA-1.5 29.60 51.92 51.08 52.07' in p(21)
assert '79.98 80.21' in p(20) and '54.27 52.07' in p(20)
print((5427-5207)/100,(8021-7998)/100)
