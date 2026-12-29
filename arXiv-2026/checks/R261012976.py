# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261012976.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '0c50cb7a07e17de9e8501f3fe1a6e9ab0768bf4e98e0f9a891811c25ff632d8b', 'PDF version mismatch'
print('R261012976', 'PDF SHA-256 OK')
def check(row, stated):
    avg = F(sum(row),len(row))
    print('mean, stated',float(avg/1000),stated/1000)
    return abs(avg-stated) <= 1   # two half-unit rounding allowances
g = [131,213,314,406,495,721,713]
p = [40,104,336,168,235,491,467]
assert all(x>0 for x in g+p)
assert not check(g,6947-6522) and check(p,7088-6825)
assert check([6120,6512,6838,7159,7484,7795,8095],7143)
assert check([5590,5928,6199,6505,6832,7131,7454],6520)
assert check([5578,5937,6188,6514,6824,7139,7446],6518)
