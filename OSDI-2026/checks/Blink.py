# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'Blink.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='48b8dd87850304107ff3414c31d1856b6fa9db0b763cd61f6e342b7d2801da6e'
print('Blink PDF verified')
from decimal import Decimal as D, ROUND_HALF_UP
def matches(x,s):
    return x.quantize(D(s), rounding=ROUND_HALF_UP)==D(s)
for v in ['0.63','0.38','1.75','0.75']:
    assert (D(v)*10)%1!=0
for counts,means,pcts in [
 ([1471,548,113,113,5,14],'183.9 68.5 14.1 14.1 0.63 1.75 283.0','65 24 5 5 0.2 0.6 100'),
 ([1494,634,116,81,3,6],'186.8 79.3 14.5 10.1 0.38 0.75 291.8','64 27 5 3 0.1 0.3 100')]:
    total=sum(counts)
    for c,m,p in zip(counts+[total],means.split(),pcts.split()):
        assert matches(D(c)/8,m)
        assert matches(D(c)*100/total,p)
    print('compatible example only:',counts,'total',total)
