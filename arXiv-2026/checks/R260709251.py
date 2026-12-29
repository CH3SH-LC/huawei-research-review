# https://arxiv.org/pdf/2607.09251v2
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260709251.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='7928ba1b8b735a032ea8475a3b22a1073899ce5b4402cea689c4c6abd1a42f6a'
with fitz.open(pdf) as doc:
    assert len(doc)==13
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 5, 9]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260709251 PDF verified')
assert 'Huawei Company' in p(1)
assert 'proved 14 pairs equivalent' in p(5) and 'VeriEQL proved 51 pairs equivalent' in p(5)
assert all(s in p(9) for s in ['180 pairs','14 EQ results','VeriEQL proved 51 pairs','jointly proved 7 pairs','SQLSolver proved 7 additional pairs','42 pairs for which SQLSolver had no EQ result'])
assert 14+115+51==51+129==180
assert 14==7+7 and 51!=7+42
print('VeriEQL exclusive',51-7,42,'union',14+51-7,7+7+42)
