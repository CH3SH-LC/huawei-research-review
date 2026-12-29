# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'PQoS.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='0cd1f09d84ca91b9c520fd2b5773ac34e9139f654bcc82e49d9fa983a8b68f89'
print('PQoS PDF verified')
def mae(y):return .4+(388.5-y)*.8/(388.5-127.5)
def db(x):return (x-92)*10/(601-92)
print('graph estimates: dB, MAE there, MAE at 0',db(232),mae(241),mae(404.5))
assert db(234)<3 and mae(244)>.02*40 and mae(404.5)<.4
