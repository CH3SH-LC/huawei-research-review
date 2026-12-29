# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260706202.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '7eac6b34151c8546f9d55d2e3b9abdfc49cab15cc283258d17e4fe1ad2b72abe', 'PDF version mismatch'
print('R260706202', 'PDF SHA-256 OK')
def widths(n):
    E=range(n)
    target=0
    L,R,CL=0,n,0
    seen=set()
    trace=[]
    for step in range(12):
        gap=(R-L+3)//4
        state=(L,R,CL,gap)
        trace.append(R-L)
        if state in seen: return trace
        seen.add(state)
        assert gap>=1
        p=[L,L+gap,L+2*gap,L+3*gap,R]
        c=[CL]+[sum(e<cut for e in E) for cut in p[1:4]]
        q=next((j for j in (1,2,3) if target<c[j]),4)
        L,R,CL=p[q-1],p[q],c[q-1]
        assert R>L and (R-L+3)//4!=0
    raise AssertionError('No repeated state found')
assert widths(4)==[4,1,1]
assert widths(256)==[256,64,16,4,1,1]
assert F(392,50)==F('7.84')<10
print('widths',widths(4),widths(256),'bandwidth ratio',392/50)
