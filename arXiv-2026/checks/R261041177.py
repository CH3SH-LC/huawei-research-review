# https://arxiv.org/pdf/2610.41177v2
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261041177.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='a095b49fca0778051658075464eaafabf863172d8e56bd44f347078da2d1d14c'
with fitz.open(pdf) as doc:
    assert len(doc)==13
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 3, 10]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261041177 PDF verified')
assert 'Trajectory states 10,000 2,500 Source tasks 5,795 1,380' in p(3)
assert '5,795 training and 1,380 test source tasks' in p(10)
rows=[(5000,1250),(3806,972),(1031,243),(163,35)]
for a,b in rows:assert f'{a:,} {b:,}' in p(10)
assert list(map(sum,zip(*rows)))==[10000,2500]
print('Differences',10000-5795,2500-1380)
