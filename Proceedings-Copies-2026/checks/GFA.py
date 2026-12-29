# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'GFA.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='05b9f1859a1f2c831b6a7a7e95942174724b46ff605ce36fe039f0000766d686'
print('GFA PDF verified')
p,r=100,5
U,M,Ut=(p,r),(p,p),(r,p)
def mul(a,b):
    if a[1]!=b[0]: return None
    return a[0],b[1]
assert mul(U,M) is None and mul(M,Ut) is None
assert mul(mul(Ut,M),U)==(r,r)
print('Printed factors:',U,M,Ut,'transposed first factor instead:',(r,r))
