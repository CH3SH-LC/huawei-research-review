# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'SINR.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='8bf05c0655b4dbe966053ec1937aa05d0e8d2abc63c2776b59f005fc59d6c5d9'
print('SINR PDF verified')
for sigma in [1,.01,.0001]:
 def g(d):return math.exp(-(d*d)/(2*sigma*sigma))
 sample=g(0)+g(sigma)
 outside=g(sigma)
 print(sigma,sample,outside)
 assert sample>1 and 0<outside<1
