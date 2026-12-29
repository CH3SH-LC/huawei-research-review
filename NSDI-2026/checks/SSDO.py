# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'SSDO.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='2e15ea55c21e72508177d758dffef047c49bf23e88297cb1c80a374dbdcc679a'
print('SSDO PDF verified')
cap=(4,1,1,4,4)
paths=((0,1,2),(0,3,4))
def use(x):
    return [sum(f for f,p in zip((x,1-x),paths) if e in p)/cap[e] for e in range(5)]
U=use(F(1,2))
R={}
for path in paths:
    for e in path: R[e]=U[e]-F(1,2)/cap[e]
assert R[0]==F(1,8)
def caps(u):
    return [max(0,min((u-R[e])*cap[e] for e in p)) for p in paths]
lo,hi=0,max(U)
while hi-lo>F(1,10**9):
    u=(lo+hi)/2
    if sum(caps(u))>1: hi=u
    else: lo=u
x=caps(hi)[0]/sum(caps(hi))
opt=max(use(F(1,4)))
assert opt==F(1,4) and abs(max(use(x))-F(3,10))<F(1,10**8)
print('path 1, actual max, optimum:',float(x),float(max(use(x))),float(opt))
