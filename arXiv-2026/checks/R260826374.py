# https://arxiv.org/pdf/2608.26374v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260826374.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='730b94482762af025e85bd9b7f4b3d7f98335d4a161fc2f7bf2cff7c299a6768'
with fitz.open(pdf) as doc:
    assert len(doc)==9
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 3]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260826374 PDF verified')
assert 'GSM8K 91 16 (5.2×)' in p(3) and 'BBH 49.5±0.6 51.8±0.6' in p(3)
assert 'remain within the reported standard deviations' in p(3)
assert 90.5/16.5>5.25 and 51.75-49.55>2*.65
print(91/16,90.5/16.5,round(51.8-49.5,1),2*.6)
