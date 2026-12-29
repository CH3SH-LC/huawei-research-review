# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'FedBNR.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='1011f5ae0665cebe6504d2e0a481105ac547a73aa820484d9cc749d8413d9fc5'
print('FedBNR PDF verified')
import itertools
a,b,c,x,m,t,n=3,6,9,6,3,3,1
k=x*x+c
v=math.sqrt(max(2*c,2*b*b)/min(2*c,2*a*a))
bound=2*math.exp(-2*m*t*t/v**(4*n))
sums=[sum(s) for s in itertools.product([2*c,2*x*x],repeat=m)]
for d in (m-1,m):
 errors=[abs(F(s,d)-k) for s in sums]
 prob=F(sum(e>=t for e in errors),len(sums))
 print(d,sorted(set(F(s,d) for s in sums)),prob,bound)
 assert min(errors)==9 and prob==1 and bound<.0685
