# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'PolicyCache.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='dc7be35a21bedfcba120ca806a5ab473a3d1fad1e73d5588d52195ea29bb269c'
print('PolicyCache PDF verified')
b=900
T=F(b+1,2*b)
assert T<1
x,y,alpha=F(9,10),F(7,10),F(25,1000)
assert (1+alpha)*y<(1-alpha)*x and (1-alpha)*(x+y)>1
for a in (x,y):
    assert not any(s<T for s in (a,x+y))
print('n=1, upper bound / capacity',float(T),'two flows: neither increases')
