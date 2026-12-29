# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260107389.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'db389580692218ed986ef68109714caa4e20e9b3067d1e2d75a3a1df22cf85fa', 'PDF version mismatch'
print('R260107389', 'PDF SHA-256 OK')
a=[(1000,500,.067,4.417),(2000,500,.042,3.117),(4000,500,.051,4.812)]
b=[(2000,500,.042,3.117),(2000,1000,.034,2.526),(2000,2000,.057,2.849)]
assert a[1]==b[0] and len(set(x[:2]for x in a+b))==5
assert all(s<r for i,j,s,r in a+b)
print('rows',len(a+b),'shared',a[1])
