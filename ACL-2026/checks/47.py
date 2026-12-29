# 2026.acl-short.1 | PDF pp. 3/4
# https://aclanthology.org/2026.acl-short.1.pdf
if not __debug__: raise RuntimeError("Run without -O")
from statistics import mean
a,b,c=map(mean,[[87.8,95.1,93.8,85.2,89.3],[88.9,94.5,93.4,85.3,89],[83.6,89.7,91.8,81.5,84.6]])
print(a,b,c)
assert round(a-b,2)==.02 and round(c,1)==86.2 and b-90>.1
