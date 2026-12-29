# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'CCE.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='cc33b918b04c8f4cd35f551195605ed487366f72648711f3c035a5c44c8098b9'
print('CCE PDF verified')
# Fixed table of feature pairs and given labels. No model calls.
for m in (2,3,20):
    alpha=F(2,m)
    rows=[((j,j),int(j!=0)) for j in range(m)]
    def good(mask):
        return sum(y==0 or any((mask>>i)&1 and z[i]!=0 for i in range(2)) for z,y in rows)
    ok=[s for s in range(4) if good(s)>=m*alpha]
    assert ok==[1,2,3]
    factor=math.log(alpha*m)
    assert min(bin(s).count('1') for s in ok)==1>factor
    print('context size',m,'minimum 1, factor',factor)
# Illustrate the all-features rule on every prefix of a fixed table.
# The general proof applies to any n>=1 and any length.
for n in range(1,6):
    all_columns=(1<<n)-1
    rows=[(x,int(x>0)) for x in range(1<<n)]
    key=0
    for t,(_,label) in enumerate(rows,1):
        prev=key
        if label:key=all_columns
        feasible=[s for s in range(1<<n) if all(y==0 or x&s for x,y in rows[:t])]
        opt=min(bin(s).count('1') for s in feasible)
        assert (prev&key)==prev and key in feasible and bin(key).count('1')<=n*opt
    for k in range(10):
        if F(1,2**k)<F(1,n):assert F(1,2**(k+1))<F(1,n)
print('prefix checks and initialization inequality verified')
