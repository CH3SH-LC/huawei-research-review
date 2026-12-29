# https://arxiv.org/pdf/2611.10412v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261110412.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='11055649e728a44d1c1f457803bac98157a72f366a944e6cad6c76b4d8378cf7'
with fitz.open(pdf) as doc:
    assert len(doc)==26
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 15]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R261110412 PDF verified')
import re
ns=[tuple(map(int,z)) for z in re.findall(r'\(n=(\d+)/(\d+)\)',p(15))]
assert [sum(t)for t in zip(*ns)]==[120,106] and ns[-1]==(24,18)
assert '0 83 75 88 67 44' in p(15) and '13.6%, 3/22' in p(15) and '1.6% recovery (1/64)' in p(15)
assert [k for k in range(19) if round(100*k/18)==44]==[8]
print(ns,100/64,300/22,800/18)
