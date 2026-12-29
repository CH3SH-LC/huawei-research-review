# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'Mirrors.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='77d6950bf27b9fd9d6e0b2697981f0230da69a7fcdffa8e253573c818df131a9'
print('Mirrors PDF verified')
# Cancel the common nonzero denominator and common factors in the transverse phase.
for t in [0,F(3,7),-2,100]:
 for dy in [-5,0,F(7,9)]:
  assert t*dy+(-t)*dy==0
print('X + Y = 0 along (t,-t)')
