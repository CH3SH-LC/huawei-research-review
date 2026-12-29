# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'v19-p4209-zhang.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='76bdaaaeaf8ff5a945e3e98ad5fd660c48a5fad3f0afcd77398573130591e810'
print('v19-p4209-zhang PDF verified')
bank=100*(6753.2-6330.7)/6753.2
jitter=100*(28.6-15.2)/28.6
assert round(bank,2)==6.26 and round(jitter,2)==46.85
assert 1-(15.2-.05)/(28.6+.05)<.5
print('throughput reduction %, jitter reduction %',bank,jitter)
