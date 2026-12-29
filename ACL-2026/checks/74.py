# 2026.acl-long.1424 | PDF pp. 14/17
# https://aclanthology.org/2026.acl-long.1424.pdf
if not __debug__: raise RuntimeError("Run without -O")
from statistics import variance
upper=max(variance([0,3*m-1,1]) for m in (.5195,.5205))
print(upper)
assert upper<.270395
