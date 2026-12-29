# https://arxiv.org/pdf/2610.13184v2
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261013184.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='74041e7c3efdf8e8ca2466071dc38d31060bf7b6f27f8211d8d51e2a57dcdfbd'
with fitz.open(pdf) as doc:
    assert len(doc)==21
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 7]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R261013184 PDF verified')
s='0.008 0.006 0.002 0.005'
assert 'InternVL3-8B (Zhu et al., 2025) '+s in p(7) and 'InternVL3-8B 0.0117' in p(7) and 'group-level averages' in p(7)
hi=max(map(F,s.split()))+F(5,10000)
lo=F('0.0117')-F(5,100000)
assert hi<lo
print(float(hi),float(lo))
