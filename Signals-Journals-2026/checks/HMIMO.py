# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'HMIMO.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='1d3201a95df67f6b737b2eb838292f1c5f7cf790e45c60e45b4c0879d5099b49'
print('HMIMO PDF verified')
M=40
f=28e9
c=3e8
delta=c/(8*f)
beta=29.56*f/1e9
alpha=.6
psi=2*math.pi/5
s=(psi-delta*beta)/(2*math.pi*delta*f/c)
assert -1<s<1
on=[n for n in range(M) if math.cos(n*psi)>0]
ratio=2/M*sum(math.exp(-2*alpha*delta*n) for n in on)
print('angle in degrees, active count, ratio', math.degrees(math.asin(s)),len(on),ratio)
assert len(on)==24 and 1.163<ratio<1.164
