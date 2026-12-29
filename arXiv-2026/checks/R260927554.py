# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260927554.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '687f39da7c2a836d1613af80f5fd43112ec99e569f9afe2e73c326f4301cc6d9', 'PDF version mismatch'
print('R260927554', 'PDF SHA-256 OK')
# Table 1. Means in hundredths, columns in printed order, PhyMo last.
rows = [[8261,8344,8365,8382,8369,8365,8313,8262,7586,7794,8480],
        [9444,9527,9517,9521,9518,9517,9518,9463,9219,9444,9535],
        [7340,7498,7737,7623,7550,7733,7733,7738,7267,7372,7931],
        [9638,9338,9765,9761,9764,9778,9776,9745,9123,9381,9836],
        [9608,1311,9277,9695,9648,9607,9624,3881,2901,6059,9684]]
ranks = [1+sum(x>r[-1] for x in r[:-1]) for r in rows]
assert ranks == [1,1,1,1,2] and rows[-1][3] == max(rows[-1])
print('mean ranks',ranks)
# Table 3(c). The weighted sum of changes is at most their maximum.
k2 = [8695,8283,7687,8385]
k3 = [8725,8317,7670,8480]
delta = [b-a for a,b in zip(k2,k3)]
assert max(delta[:3])+1 < delta[3]-1
print('component and Mean changes',[x/100 for x in delta])
# Eq. (43): grouping by (X,D(X)) yields exactly the same groups as X.
# Finite example illustrating the conditional-expectation identity.
sample = [(0,0),(0,2),(1,3),(1,4)]
for x,_ in sample:
    assert [v for u,v in sample if u==x] == [v for u,v in sample if (u,u*u)==(x,x*x)]
