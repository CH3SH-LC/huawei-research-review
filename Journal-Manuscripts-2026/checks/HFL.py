# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'HFL.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='4893d8bf6f8659060cd5378b6299bde30914364a38c1f5c2051fdc7554ad48e1'
print('HFL PDF verified')
loss=2
gradient=0
G=1
# P=1. The loss difference and all noise and gap terms vanish.
rhs=F(4,3)*G**2
print(loss**2,gradient**2,rhs)
assert gradient**2<=rhs<loss**2
