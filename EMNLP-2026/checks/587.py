# 2026.findings-emnlp.1612 | PDF pp. 5/16/17
# https://aclanthology.org/2026.findings-emnlp.1612.pdf
if not __debug__: raise RuntimeError("Run without -O")
from statistics import mean
lhs=mean((2*x)**2 for x in [-1,1])
rhs=mean(x*x for x in [-1,1])
print(lhs,rhs)
assert lhs>rhs
