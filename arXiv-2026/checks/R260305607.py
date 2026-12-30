# https://arxiv.org/pdf/2603.05607v2
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260305607.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='555f801b70e1f4fea964ca8d548a9d8ec8411ef86d6c55cbd15fe91d35f56620'
with fitz.open(pdf) as doc:
    assert len(doc)==31
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 11, 12]}
def p(n):return text[n]
assert 'HUAWEI' in p(1).upper()
print('R260305607 PDF verified')
assert all(t in p(11) for t in ['16.63 57.51','82.92 20.16','4.44 50.84','85.40 20.32'])
assert 'CD by 80% and 58%' in p(12) and '62% reduction in CD' in p(12)
for x,y,z in [(57.51,20.16,58),(50.84,20.32,62)]:
 low=100*(1-(y+.005)/(x-.005))
 high=100*(1-(y-.005)/(x+.005))
 assert z+.5<low or z-.5>high
 print(low,100*(1-y/x),high)
