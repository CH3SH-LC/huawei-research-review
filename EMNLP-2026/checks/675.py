# 2026.emnlp-industry.181 | PDF pp. 4/5
# https://aclanthology.org/2026.emnlp-industry.181.pdf
if not __debug__: raise RuntimeError("Run without -O")
from itertools import combinations
# For these equal-length two-character strings the number of substitutions is minimal.
a,b,c=[sum(i!=j for i,j in zip(x,y))/2 for x,y in combinations(["AA","BA","AB"],2)]
print(a,b,c,(.9**2+.1**2)/2,.5**2)
assert a+b<min(a+c,b+c) and (.9**2+.1**2)/2>.25
