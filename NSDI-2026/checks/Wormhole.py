# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'Wormhole.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='46f113c39d14a55b5f38cb0ea95a6933e5ead5b59894b2450561a9fe6914d502'
print('Wormhole PDF verified')
ratio=F(9*60,5)
limit=F(19*60,9)
seconds=F(9*3600,1012)
assert ratio==108 and ratio<limit<127 and round(seconds)==32
print('factor, rounded-input upper bound, seconds at 1012x:',ratio,float(limit),float(seconds))
