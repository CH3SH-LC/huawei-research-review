# https://arxiv.org/pdf/2603.00903v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260300903.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='61b5fa0f4f50976f826985c28f05d0ccae23dc14c86b81fbd3f4150cbe6080ad'
with fitz.open(pdf) as doc:
    assert len(doc)==36
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 36]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260300903 PDF verified')
s=p(36)
assert 'run with 3 random seeds' in s and 'standard errors across 10 seeds' in s
assert all(v in s.split('Table 12:')[1] for v in ['PackNet 0.292 ± 0.071','ProgressiveNet 0.325','CompoNet 0.208'])
print([.071*math.sqrt(n) for n in [3,10]])
