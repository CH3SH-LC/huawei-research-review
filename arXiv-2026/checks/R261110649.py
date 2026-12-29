# https://arxiv.org/pdf/2611.10649v2
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261110649.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='82a898bdd00d1c59dabbf2b81e2d8c24024ece90977bf72a4aad48e36c5fb301'
with fitz.open(pdf) as doc:
    assert len(doc)==16
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 6, 7, 8]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261110649 PDF verified')
assert 'In Table 4' in p(6) and 'and context length' in p(6)
assert 'L ∈{512, 16384}' in p(7) and 'L = 1 is decode' in p(8)
t=p(8).split('Table 4.')[1].split('in compute-bound')[0]
assert '512' not in t
for row in ['1 1 1.31','16 1 1.75','1 1 5.04','16 1 4.47']:
    assert row in t
assert t.count('1 16384 ')>=2 and t.count('16 16384 ')>=2
print('B=16, M for L=1 or 512:',16*1,16*512)
