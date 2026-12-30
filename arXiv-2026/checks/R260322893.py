# https://arxiv.org/pdf/2603.22893v3
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260322893.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='2eedbef669ab2497f22bcdbd12aa544b7569a5f085587ab285da987c4f4f6a4d'
with fitz.open(pdf) as doc:
    assert len(doc)==16
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 7]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260322893 PDF verified')
assert all(s in p(7) for s in ['STORM∗[68] 22.03','SLARM-W 23.20','SLARM-F 23.51','over 1.5 dB','25.86','27.49'])
assert 2351-2203+1<150
print([(v-2203)/100 for v in [2351,2320]],(2749-2586)/100)
