# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'v19-p2817-zhou.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='0db853899a59f8ed0dbad654ee2046aab20cd3a167ed4ef28f1b4a403259c863'
print('v19-p2817-zhou PDF verified')
# A finite illustration of the rank argument. No model or benchmark.
xs=[1,4,9,16,25,36,49]
for i,x in enumerate(xs):
    pool=set(range(len(xs)))-{i}
    out=set()
    while pool and len(out)<2:
        j=min(pool,key=lambda t:abs(xs[t]-x))
        out.add(j)
        pool={t for t in pool if abs(xs[t]-x)<abs(xs[j]-xs[t])}
    assert out==({i-1,i+1}&set(range(len(xs))))
for n in [4,8,16,32,64]:
    avg=F(sum(range(n)),n)
    pairs=F(2*sum(d*(n-d) for d in range(1,n)),n*(n-1))
    assert avg==F(n-1,2) and pairs==F(n+1,3)
    print(n,'mean distance to minimum',avg,'distinct pair mean',pairs)
