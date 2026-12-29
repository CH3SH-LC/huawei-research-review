# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260521325.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '5a901019bc4f83f6e16b8105130296d8f0604c1a78300f8fd8c37fc694a8c7c8', 'PDF version mismatch'
print('R260521325', 'PDF SHA-256 OK')
# Two-by-two exact arithmetic only. Row major.
I=(1,0,0,1)
L=(0,0,1,0)
Z=(0,0,0,0)
def add(a,b,sign=1):return tuple(x+sign*y for x,y in zip(a,b))
def mul(a,b):return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2)for j in range(2))
A=add(I,L)
Y=add(I,L,-1)
assert mul(L,L)==Z and mul(Y,A)==I
res=add(I,mul(Y,add(I,L,-1)),-1)
new=add(Y,mul(res,Y))
assert new==A and mul(new,A)==(1,0,2,1)
# Algorithm 1, input L=0. Updated L is 2I.
X=I
for k in [1,0]:
 X=mul(add(I,tuple(2*int(i==j==k)for i in range(2)for j in range(2))),X)
assert X==(3,0,0,3)
print('refined product',mul(new,A),'column sweep',X)
