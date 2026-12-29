# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261207376.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '6403af4bdf93fda5a371dff9204c4ab2f6556853aac6e1b52982076063deff10', 'PDF version mismatch'
print('R261207376', 'PDF SHA-256 OK')
n = 6104
hits = [i for i in range(n+1) if abs(F(100*i,n)-28) <= F(1,20)]
assert hits == list(range(1707,1713))
f1 = [F(100*i,3*n) for i in hits]
print(hits, 'F1 range',float(min(f1)),float(max(f1)))
assert F('9.25') < min(f1) <= max(f1) < F('9.35')
