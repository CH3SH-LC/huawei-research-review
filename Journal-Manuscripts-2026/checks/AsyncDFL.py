# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'AsyncDFL.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='f9b291f4285309166b070666d6ca76fb0b377d39bdd78e1264b71ff0467ec43c'
print('AsyncDFL PDF verified')
capacity=F(3,2)
size=15
horizon=7
feasible=[s for s in range(horizon) if capacity*(s+1)>=size]
print(feasible,capacity*horizon,math.ceil(size/capacity))
assert not feasible and capacity*8<size and math.ceil(size/capacity)==10
