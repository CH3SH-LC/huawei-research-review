# https://arxiv.org/pdf/2605.05730v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260505730.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='f9d7d521a467bbd3e481602d085eefff9239d16eddb2ba076ce0d7e1878a6188'
with fitz.open(pdf) as doc:
    assert len(doc)==8
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 2, 4]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260505730 PDF verified')
assert 'post-click conversion rate through multiplication' in p(2)
assert 'ES Train 22M 2.6% 2.25% 0.58%' in p(4)
a,b,x,y=map(F,'2.6 2.25 .05 .005'.split())
lo,hi=(a-x)*(b-y)/100,(a+x)*(b+y)/100
assert hi<F('.58')-y
print(float(lo),float(hi),220000*a*b/100,220000*F('.58'))
