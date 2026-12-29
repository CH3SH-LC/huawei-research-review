# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'Wasabi.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='66a059230868c835dbeff0a52ef80e4bcdfb57cf83aaf18b11b334e2320a87e7'
print('Wasabi PDF verified')
base=[949,738,1073,246]
gain=[100*(1-F(16,n)) for n in base]
pooled=100*(1-F(4*16,sum(base)))
assert [n>98 for n in gain]==[True,False,True,False] and pooled<98
print('reductions (%)',*(round(float(g),2) for g in gain),'vs mean',float(pooled))
