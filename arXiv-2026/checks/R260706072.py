# https://arxiv.org/pdf/2607.06072v2
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260706072.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='66ebc0cb2255a27a1d609c1b03a818e4a45d520e1e35038126f1bea4db1f236e'
with fitz.open(pdf) as doc:
    assert len(doc)==6
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 5, 6]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260706072 PDF verified')
assert 'Huawei Technologies, France' in p(1)
assert 'mean rate reductions of only 1.3% for both' in p(5) and 'aggressive profile produces the largest impact' in p(5)
assert '5.1% for HAPS-NH and 9.6% for HAPS-H' in p(6)
assert 'balanced profile sits between the two (7.0% and 2.6%, respectively)' in p(6)
assert 70-51==19 and 70-51-1==18 and 13<26<96
print('HAPS-NH balanced minus aggressive, points',F(70-51,10))
