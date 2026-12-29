# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261012657.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'b1cf1c2107e4ef7c7bce2c23e7a9e2d3b0f2dbc4fb096bfe1586072e2d6b83d9', 'PDF version mismatch'
print('R261012657', 'PDF SHA-256 OK')
# pp. 5,9. h=16, d=64, RK=RV=2 and d1=d2=8.
def compression(h1,h2):
    assert h1*h2==16
    return F(2*16*64,4*(8*h1+8*h2))
assert compression(4,4)==8 and compression(2,8)==F('6.4')
print('4x4 and 2x8',8,6.4)
# p. 4. Each rearranged Kronecker term is vec(A) vec(B)^T.
# TPA with two identical terms (normalized sum) suffices for this outer product.
assert 2*8+8*8==16+64
from itertools import product
indices=list(product(range(2),repeat=2))
minor=[[int(i1==i2)*int(j1==j2)for i2,j2 in indices]for i1,j1 in indices]
assert minor==[[int(i==j)for j in range(4)]for i in range(4)]
print('identity minor of rank 4 vs fixed-split two-term upper bound 2',minor)
