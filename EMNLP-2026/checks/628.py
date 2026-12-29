# 2026.findings-emnlp.233 | PDF pp. 1/3/4/5
# https://aclanthology.org/2026.findings-emnlp.233.pdf
if not __debug__: raise RuntimeError("Run without -O")
# SHA-256 of trainer.py at linked commit: 6e2505c18da02418316e0821bb4a1d5616475f66625e2f7426c8f971595c52f4
from math import log
def terms(p,q):
    return sum(a*log(a/b) for a,b in zip(p,q)),sum(a*(a-log(b)) for a,b in zip(p,q))
vals=[terms(x,x) for x in [[.5,.5],[.9,.1]]]
print(vals)
assert all(a==0<b for a,b in vals) and abs(vals[0][1]-vals[1][1])>.01
