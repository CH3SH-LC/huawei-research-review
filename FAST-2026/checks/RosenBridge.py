# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'RosenBridge.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='50976016b8a02c03467219777aa12025b36939db1d5cd0d5b393749bce9beff7'
print('RosenBridge PDF verified')
# All times below in tenths of a microsecond.
a=[74,28,51,31,46]
total=355
gap=total-sum(a)
assert gap==125 and round(100*(a[2]+gap)/total,1)==49.6
print('gap, row 3 implied (us):',gap/10,(a[2]+gap)/10)
pairs=list(zip([419,520,710,1393,3573,11027],[199,300,421,1016,2637,7443]))
gains=[100*(1-y/x) for x,y in pairs]
assert max(1-(y-.5)/(x+.5) for x,y in pairs)<.53
assert min(gains)<27.5
print('reductions (%)',*[round(z,2) for z in gains])
