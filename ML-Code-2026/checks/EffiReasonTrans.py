# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'EffiReasonTrans.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='e2c0644944b1e5e54ce1ffd165694eb9ad8a2e2e7980251fcb7c08ac89970dc2'
print('EffiReasonTrans PDF verified')
# Static evidence only. These expressions implement the two printed length rules.
def manuscript(c,g=100,t=F(1,10),cap=1024):
 if c>cap:return 0
 return 1-F(abs(c-g),g)/t if abs(c-g)<=t*g else F(1,10)
def public(c,g=100):
 return 0 if c<g else manuscript(c,g)
assert (manuscript(95),public(95))==(F(1,2),0)
assert manuscript(105)==public(105)==F(1,2)
# Figure 5 rightmost panel. Blue and green bar heights in PDF points, left to right.
# PyMuPDF: page index 8, get_drawings, rectangles width 2..2.5,
# x0>490, y0>430, bottom around 548.37, height>5, sorted by x within each color.
blue=[27.5979,31.8336,27.2020,28.3830,27.5121,29.0295]
green=[34.3737,22.2076,27.7562,29.0427,23.0191,24.5894]
ratios=[x/y for x,y in zip(blue,green)]
print('length 95',manuscript(95),public(95),'8B over enhanced 1.5B latency',ratios)
assert ratios[0]<1 and max(ratios)==ratios[1] and max(ratios)<1.44
