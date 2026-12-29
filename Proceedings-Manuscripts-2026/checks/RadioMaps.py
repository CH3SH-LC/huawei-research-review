# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'RadioMaps.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='c829f8bfa930ff45a5b1d76cd84d14b1a4c74799ea5a78a247bc854ce5f63883'
print('RadioMaps PDF verified')
ratios=[F(a,b) for a,b in [(76,33),(76,42),(84,48),(72,39)]]
lower=F(755,335)
assert ratios[0]>lower>2 and max(ratios)-1<F(3,2)
print('ratios',[float(r) for r in ratios],'UC1 lower bound',float(lower))
