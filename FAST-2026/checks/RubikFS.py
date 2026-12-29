# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'RubikFS.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='223941d786238df1888b79f925ea94a98c524f234d9077397e1d0f5a70a0c187'
print('RubikFS PDF verified')
# Exact hundredths of a second, in table order.
rows=[(4089,190,84),(16311,28788,20837),(12669,18045,14081),(1269,-105,-178),(8473,1644,421),(21226,2906,1871)]
totals=[100*F(n-r,b+n) for b,n,r in rows]
extra=[100*F(n-r,n) for b,n,r in rows if n>0]
assert 0<min(totals) and max(totals)<min(extra)
assert [round(float(x),2) for x in (min(extra),max(extra))]==[21.97,74.39]
print('total time reduction (%)',*[round(float(x),2) for x in totals])
print('positive overhead (%)',*[round(float(x),2) for x in extra])
