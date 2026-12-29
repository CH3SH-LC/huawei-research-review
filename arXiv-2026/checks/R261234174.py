# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261234174.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '65878ed602d092c3a50eed9719070c2c9355a4142c0b8740ac122a8091a0fe30', 'PDF version mismatch'
print('R261234174', 'PDF SHA-256 OK')
from itertools import product
def index(methods):
    return set(product(['SW','SWE-V'], ['MT','OnVir'], methods))
expected = index(['MTPref','SeqRouter','DialRouter'])  # p. 8
actual = index(['MTPref','ProRe'])  # Table 11, Ours = ProRe
assert len(expected & actual) == 4
assert len(expected - actual) == 8
print('absent from Table 11',sorted(expected - actual))
