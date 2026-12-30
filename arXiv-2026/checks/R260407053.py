# https://arxiv.org/pdf/2604.07053v2
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260407053.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='d0d14650656e537bb7dfc81679afaf530e3ad08b8482c0ccddfe34eea807707e'
with fitz.open(pdf) as doc:
    assert len(doc)==14
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 6]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260407053 PDF verified')
s=p(6).split('Table 2.')[0]
assert '20× fewer Gaussians' in s and s.count('247,153')==2
vals=[496087,398212,5550940]
assert all(format(v,',') in s for v in vals)
print([v/247153 for v in vals])
