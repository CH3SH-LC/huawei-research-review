# https://arxiv.org/pdf/2610.06762v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261006762.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='63711048bcc16fc5ee75419a8979ba51a6ee521b2d82cc52326e7cffc338551e'
with fitz.open(pdf) as doc:
    assert len(doc)==15
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 10, 13, 14]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261006762 PDF verified')
assert 'time parameter' in p(10) and 'temporal variation require several hours' in p(13)
assert all(v in p(14) for v in ['neon NEF 100,000 142 11m 35s','dynamic_flag 250,000 86 48m 20s','fire 250,000 36 1h 55m'])
t=11*60+35
assert F(100000,1)/(t+F(1,2))>F('143.78')>F('142.5')
assert 48*60+20<3600 and round(250000/(48*60+20))==86
print('Neon whole-run it/s',100000/t,'implied seconds at 142',100000/142)
