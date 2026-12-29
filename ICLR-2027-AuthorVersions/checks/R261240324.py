# https://arxiv.org/pdf/2612.40324v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261240324.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='b4740206771f7e5ba6717fd60578c623d24e69e5fe16022e7c2c9d63277ea2ee'
with fitz.open(pdf) as doc:
    assert len(doc)==40
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 7, 17, 19, 20, 22]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261240324 PDF verified')
from statistics import median
assert 'unit axis' in p(7) and '(7)' in p(7) and '(8)' in p(7)
assert 'with si > 0' in p(17)
a=p(19).split('3: for each key')[1]
assert '∥˜mi∥2' in a.split('6: end for')[0] and '7: τ ←median' in a
assert 'T0 = 100 and W = 128' in p(20)
assert 'ρ = 10' in p(22) and 'γ = 2' in p(22)
q=[(1,0),(-1,0),(0,1),(0,-1)]*25
mu=tuple(F(sum(col),len(q))for col in zip(*q))
S=[[F(sum(v[i]*v[j] for v in q),len(q))for j in range(2)]for i in range(2)]
assert mu==(0,0) and S==[[F(1,2),0],[0,F(1,2)]]
# R S R^T=S and R mu=mu for every orthogonal R, hence the same for the 128-position mixture.
rho=10
c=S[0][0]+rho*(S[0][0]+S[1][1])/2
assert c==F(11,2)>0
keys=[(1,z)for z in [0,1,2,-3]+[y for x in range(4,130)for y in (x,-x)]]
assert len(set(keys))==len(keys)==256 and (0,0) not in keys
mean=tuple(F(sum(col),len(keys))for col in zip(*keys))
assert mean==keys[0]==(1,0)
M=tuple(mu[j]+c*(keys[0][j]-mean[j]) for j in range(2))
norm2=sum(x*x for x in M)/c
logw=[c*z*z/2 for x,z in keys]
assert M==(0,0) and norm2==0
assert logw[0]==0<median(logw) and all(x>0 for x in logw[1:])
print('Line 5: squared norm',norm2,'before division. Line 7: importance zero for the first key.')
