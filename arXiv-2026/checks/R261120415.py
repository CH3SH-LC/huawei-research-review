# https://arxiv.org/pdf/2611.20415v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261120415.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='c4be7603c583b0191ce048fa1f88d88304d33d83773df0b4a234c49f6a7e2b6e'
with fitz.open(pdf) as doc:
    assert len(doc)==9
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 3, 4, 5]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261120415 PDF verified')
from itertools import product
assert 'n tokens ending at position t' in p(3) and '152k' in p(3)
assert 'number of all n-grams is' in p(5)
# Binomial coefficient transcribed from p. 5, left column.
pairs=list(product('ab',repeat=2))
assert len(pairs)==4 and len(set(map(frozenset,pairs)))==3 and math.comb(2,2)==1
v=152000
assert v**2==23104000000 and math.comb(v,2)==11551924000
print(v**2,math.comb(v,2))
