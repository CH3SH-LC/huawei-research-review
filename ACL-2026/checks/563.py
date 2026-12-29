# 2026.findings-acl.1424 | PDF pp. 14
# https://aclanthology.org/2026.findings-acl.1424.pdf
if not __debug__: raise RuntimeError("Run without -O")
from statistics import mean
def metrics(xs):
    # Transport to a point mass at zero has a unique destination.
    return mean(map(abs,xs)),abs(mean(xs))
(d,e),(D,E)=metrics([1]),metrics([-2,2])
print(d,e,D,E)
assert d<D and e<=d and E<=D and e>E
