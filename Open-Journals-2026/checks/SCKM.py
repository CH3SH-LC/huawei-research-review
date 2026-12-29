# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'SCKM.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='572bfb41393b1915aa6f544b71e7cd7a7a79129fda80b5521f9946157fe660c8'
print('SCKM PDF verified')
C=4*math.gamma(2/3)/(3**(2/3)*math.pi)
mass=C*(2*math.gamma(1/3)/3)**2
assert 2.6437<mass<2.6439
print('mass at scales (1,1) and (2,2)',mass,4*mass)
for x,y,r,want in [(-1,0,F(0),(1,-1)),(1,1,F(1,2),(F(27,4),F(21,4)))]:
    lhs=abs(x+r*y)**3+abs(y+r*x)**3
    rhs=(1+r**3)*(x**3+y**3)+3*r*(x*x*y+x*y*y)
    assert lhs!=rhs and (lhs,rhs)==want
    print('quantities negated',lhs,rhs)
row=[805,703,595,498,440,172,630,310,412,232,703]
assert row.index(min(row))==5 and row.index(max(row))==0
print('minimum, maximum, SCKM',min(row)/100,max(row)/100,row[-1]/100)
