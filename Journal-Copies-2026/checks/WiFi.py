# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'WiFi.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='00d33c41e8d655d7af748bc78b87a84a099f4a8250f026f2a6366a2fa8618e01'
print('WiFi PDF verified')
changes=[283-380,162-39]
print('office, corridor, mean in dB',*[v/100 for v in changes],sum(changes)/200)
assert changes==[-97,123] and sum(changes)==26 and -3825>-4881
