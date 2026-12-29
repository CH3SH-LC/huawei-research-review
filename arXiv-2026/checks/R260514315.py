# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260514315.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '15abf1a47b6075bc817062fa4000c5f8489a90267f1bde471c77aaae9501403b', 'PDF version mismatch'
print('R260514315', 'PDF SHA-256 OK')
# Tables 4 and 7 in tenths of a second
a,b,t=381,142,96
assert (2*a-1)/(2*t+1)>(2*b+1)/(2*t-1)>1
assert round(a/t,1)==4 and round(b/t,2)==1.48
print(a/t,b/t)
