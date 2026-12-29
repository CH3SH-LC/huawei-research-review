# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261011833.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '9e8fe1570e21b13217915c3f8168e8fe970c502914eff0d5641057d07fa103ea', 'PDF version mismatch'
print('R261011833', 'PDF SHA-256 OK')
# pp. 6,31. X=Y=Z=(1-s)^(-1) has derivative (1-s)^(-2)=YZ.
import cmath
P=5
C,lam=F(1), F(1,2)
assert 1 < C/lam
print('common t*',-math.log(1-lam/C)/lam)
for s in (0,F(1,2),F(99,100)):
    u=F(1)/(1-s)
    assert F(1)/(1-s)**2 == u*u
    energies=[3*u*u]*4
    assert energies[0]/sum(energies)==F(1,4)
    assert sum([energies[0],energies[3]])/sum(energies)==F(1,2)
print('individual share 1/4, conjugate pair share 1/2')
# pp. 5-6, shift x=1 and r=1.
f=[cmath.exp(-2j*math.pi*y/P)/math.sqrt(P) for y in range(P)]
multiplier=(f[1]/P)/f[0]
printed=cmath.exp(2j*math.pi/P)/P
assert abs(multiplier-printed)>0.1
print('row 0 multiplier',multiplier,'printed',printed)
# pp. 10,32
for ns in ((3,3,3),(4,3,2),(5,2,2)):
    pairs=sum(n**2 for n in ns)
    per_example=sum(n*n for n in ns for _ in range(n))
    assert pairs!=per_example
    print(ns,'ordered pairs',pairs,'sum of per-example squares',per_example)
