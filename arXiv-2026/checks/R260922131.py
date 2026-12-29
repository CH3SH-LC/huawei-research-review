# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260922131.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'fa512b563c99e38445d4ce3c3cbd0a13c5f498350865d36dbd1842c47a7f4d72', 'PDF version mismatch'
print('R260922131', 'PDF SHA-256 OK')
flap = [5878,7280,5023,6440,6376,3387,3120]
casp = [7440,7677,5345,6646,7176,3942,3300]
a,b = (F(sum(row),70000) for row in (flap,casp))
assert a-F('0.5037') > F('0.0001')
assert abs(b-F('0.5932')) < F('0.0001')
assert a < F('0.5584') < F('0.5814') < b
print('FLAP, CASP, gap (pp):',float(a),float(b),float((b-a)*100))
