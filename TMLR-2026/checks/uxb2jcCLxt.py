# Standard library, Python 3. No network, training, or inference.
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'uxb2jcCLxt.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='9d5a6759f75e52b76e4ea0f79be3e765322e95bb58ec973a24f043cf1d3bf3c6'
print('uxb2jcCLxt PDF verified')
s=sum(map(F,'761.8833 88.6691 441.3204 7.4809'.split()))
t9,t13=F('1299.3588'),F('1299.3538')
assert s==F('1299.3537')
assert abs(t13-s)<F('0.00025')<abs(t9-s)
for cost in [s,t9,t13]:
    assert round(F('6150.1188')/cost,4)==F('4.7332')
print('sum, Table 9, Table 13',*[float(c)for c in (s,t9,t13)])
