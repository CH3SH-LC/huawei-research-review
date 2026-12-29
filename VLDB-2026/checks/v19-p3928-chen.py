# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'v19-p3928-chen.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='6a257ca079c90007445b98011b39b3e269f897a1ca40ecfe0b1e447eecd07f3d'
print('v19-p3928-chen PDF verified')
bank=set(range(7,10))
ticks={2,4,6}
assert not bank.intersection(ticks)
assert F(100-13,100)==F(6000-780,6000)
print('bank months',sorted(bank),'panel ticks',sorted(ticks),'seconds per minute',60)
