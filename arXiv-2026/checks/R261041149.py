# https://arxiv.org/pdf/2610.41149v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261041149.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='07a9a79d2b961ec5cee70c52c923e68b8507920daaa42387c565a5ac9942d400'
with fitz.open(pdf) as doc:
    assert len(doc)==20
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 4, 5, 6, 11, 12]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261041149 PDF verified')
assert 'Huawei Technologies Ltd.' in p(1)
assert 'Proposition 1' in p(4) and 'errors have correlation' in p(4)
assert 'Driving this factor to zero' in p(11) and '(8)' in p(11)
assert 'κ := v(1 −ρ)/b' in p(12) and '(9)' in p(12)
# Joint mass in eighths
pairs=[(x,y,F(3 if x==y else 1,8))for x in (-1,1)for y in (-1,1)]
def E(f):return sum(prob*f(x,y) for x,y,prob in pairs)
assert E(lambda x,y:1)==1 and E(lambda x,y:x)==E(lambda x,y:y)==0
assert E(lambda x,y:x*x)==E(lambda x,y:y*y)==1
rho=E(lambda x,y:x*y)
assert rho==F(1,2)
# Coefficients for E[(y + lambda*(x-y))**2]/2
A=E(lambda x,y:(x-y)**2)/2
B=E(lambda x,y:y*(x-y))
C=E(lambda x,y:y*y)/2
lam=-B/(2*A)
assert A>0 and lam==F(1,2)
assert A*lam**2+B*lam+C==F(3,8)<A+B+C
b=0
v=1
assert (b+v*(1-rho))/(b+2*v*(1-rho))==lam
print('zero separation, rho, quadratic coefficients, unique optimum:',b,rho,A,B,C,lam)


assert 'three frontier API models' in p(5) and 'four frontier API judges' in p(6)
assert 'a single zero-shot run' in p(6) and '10-run means' in p(6)

