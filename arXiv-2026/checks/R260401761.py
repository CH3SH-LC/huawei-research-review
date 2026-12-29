# https://arxiv.org/pdf/2604.01761v2
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260401761.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='45ae90d8496e5e2c96e1f5a4f4c9e5fbe7ed426deef42ed4a0a8a182aa3c4246'
with fitz.open(pdf) as doc:
    assert len(doc)==35
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 9, 15]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260401761 PDF verified')
assert 'fixed guidance scale for fairness' in p(15) and 'control to diversity behavior across scales' in p(15)
t=p(9).split('Table 3:')[1].split('0.6283')[0]
assert all(s in t for s in ('different seeds','Wan 2.2 Depth','Wan 2.2 Canny','Control-DINO')) and 'scale' not in t.lower()
print(t)
