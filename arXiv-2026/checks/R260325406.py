# https://arxiv.org/pdf/2603.25406v3
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260325406.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='200a9146a5f3f3d9e4b3c70f97a79851f56f62be95331bcc421c851b6a3d7ec5'
with fitz.open(pdf) as doc:
    assert len(doc)==10
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 5, 7]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260325406 PDF verified')
assert 'five subtasks to be executed consecutively' in p(5)
for j,row in enumerate(['93.8 85.0 76.7 68.1 59.9 3.92','95.6 87.6 76.9 69.3 64.1 3.95','95.7 91.2 86.3 81.0 75.0 4.33','99.8 98.6 96.3 93.5 89.7 4.78','98.2 94.6 89.5 83.4 78.1 4.44']):
    assert row in p(5)
    *v,y=map(F,row.split())
    m=sum(v)/100
    print(float(m),float(y))
    assert (abs(m-y)>F('0.0075'))==(j<3)
assert '87.5 91.6 87.6 69.0 81.1' in p(5)
assert F(875+916+876+690,40)-F('81.1')>F('0.10')
assert '4.44), by 0.34' in p(7)
