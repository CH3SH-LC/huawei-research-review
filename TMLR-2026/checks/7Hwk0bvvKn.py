# Standard library, Python 3. No network, training, or inference.
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'7Hwk0bvvKn.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='02ca4995e0c228474f6e09a30c9aed59b51dff0d74937fe66aee25c56caddc42'
print('7Hwk0bvvKn PDF verified')
K=2
H=B=L1=L2=eps=1 # B denotes the paper's F
beta=3
z=F(1,2)
s2=0
assert 2*H*B/L2 < beta < 2*K*H*B/L2
assert z < min(2/L1,2*K*eps/(L1*(K+s2)))
def coefficient(k):
    return (2*beta*k*H*B-L2*beta**2)/(2*z-L1*z*z)
assert (coefficient(K),coefficient(1))==(4,-4)
print('C1 pp.8,22',coefficient(K),coefficient(1))
