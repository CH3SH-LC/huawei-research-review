# https://arxiv.org/pdf/2603.26348v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260326348.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='7677fc0d2ecab6cba4a4cfcdd399fcfcfb26259c4928df808f75fae4c852c084'
with fitz.open(pdf) as doc:
    assert len(doc)==32
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 10, 11]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260326348 PDF verified')
assert 'Overall score of 83.8%' in p(10)
assert all(s in p(11)for s in ['VRE (Ours) ✗ 7B 84.3 82.9 83.8','VRE ✓ ✓ ✓ 84.3','SFT + RL ✓ ✓ ✗ 83.8','Base Model ✗ ✗ ✗ 76.4','76.4∗'])
print((843-838)/10,(838-838)/10)
