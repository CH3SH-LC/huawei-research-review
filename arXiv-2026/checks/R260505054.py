# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260505054.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'd564c2f1ffaf762c60717f4162e93aa47679d39b0ffda2765b96165c80de6bf4', 'PDF version mismatch'
print('R260505054', 'PDF SHA-256 OK')
# Proposition 1, sphere S^1. On r<2 the metric is dr^2 + dtheta^2.
def phi(r):return 1+max(r-2,0)**3
vr,va=F(3,5),F(4,5)
assert vr*va!=0 and vr**2+va**2==1
assert 1+vr<2 and phi(1+vr)==1 and phi(3)==2
# A linear angle advances exactly, including the end of this interval.
for t in [F(j,8) for j in range(8)]:
 h=1-t
 assert va*t+h*va==va*(t+h)
# Lemma 1: h=1/k^2, h^(5/2)=1/k^5 and h^3=1/k^6.
for k in [2,4,8,16,32,64]:
 ratio=F(1,k**5)/F(1,k**6)
 assert ratio==k
 print('h, remainder/h^3',F(1,k**2),ratio)
