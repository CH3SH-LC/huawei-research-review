# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'Rebit.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='3c81d909f725363097fc4d9075d46e74281e26bb6d594d9282bf14330e8b4ba6'
print('Rebit PDF verified')
# The concave fourth root has slope 2 at 1/16. The tangent intercept is 3/8.
assert F(1,2)**4==F(1,16) and F(1,4)/F(1,2)**3==2
assert F(1,2)-2*F(1,16)==F(3,8)
assert F(9,16)/(1-F(3,8))==F(9,10)
assert F(1,2)*F(1,16)<F(3,16)**2
assert F(3,5)**2+F(4,5)**2==1
t=.2
x=math.exp(-t)
r2=(.75-.15*x)**2+(.8*x**.125)**2
print('radius squared',r2)
assert r2>1.00215
