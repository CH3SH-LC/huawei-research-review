# https://arxiv.org/pdf/2609.21298v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260921298.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='abed463b15d58cc80cf04da4bfaabc8600ff679567e6a316ef54d9fc5e631103'
with fitz.open(pdf) as doc:
    assert len(doc)==11
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 10]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260921298 PDF verified')
assert 'CDL shifts right' in p(10) and 'Cumulative Probability' in p(10)
assert p(10).count('throughput CDF')>=2
print('Fig. 6: CDL inside, CDF in caption and text')
