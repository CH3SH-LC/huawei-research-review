# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260825068.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '430b1f7b3fcfde9b4fb9fcdcfe1d0d12ad911282aefc837abb3a80dd544f46b0', 'PDF version mismatch'
print('R260825068', 'PDF SHA-256 OK')
def avg(row):
    assert len(row)==7
    return F(sum(row),700)
p = avg([7489,6763,6230,6022,5657,3916,3560])
q = avg([6367,7002,6712,6401,6444,4480,3920])
r = avg([5783,5582,2742,5059,2841,2287,2460])
s = avg([3884,5484,2760,4870,3106,2287,2840])
assert abs(p-F('56.62'))<F('0.010') and abs(r-F('38.22'))<F('0.010')
assert F('59.20')-q>F('0.010') and F('36.07')-s>F('0.010')
assert 0<q-p<F('2.58')-F('0.015') and s<r
print('Table 4 partial, partial + LRA, gain:',float(p),float(q),float(q-p))
print('Table 12 random, random + LRA:',float(r),float(s))
