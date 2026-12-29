# https://arxiv.org/pdf/2602.09109v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260209109.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='332c98cdbf0dae1c15c257f169786b0d09c5b7d895352f6699a4bb042ad4e746'
with fitz.open(pdf) as doc:
    assert len(doc)==60
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 38, 39, 40, 41, 42]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260209109 PDF verified')
assert '1 1 8 1 353.6 11.9 18.6' in p(38) and '1 8 1 1 125.5 33.4 27.2' in p(38)
assert '(DP=1, PP=1, TP=8, CP=1) is 27 GB' in p(41)
assert 'worst case decreases the vector operation from 13.1% to 12.3%' in p(39)
assert '24.2% 11.70%' in p(40) and '18.4% 26.0% 14.7% 6.6%' in p(40)
assert 'increased vector' in p(40) and 'increases to 6.6%' in p(41)
print('GB discrepancy',(270-186)/10,'share changes (pp)',[round(y-x,2) for x,y in [(12.3,13.1),(24.2,18.4),(11.7,6.6)]])
