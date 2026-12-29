# 2026.findings-acl.1075 | PDF pp. 7
# https://aclanthology.org/2026.findings-acl.1075.pdf
if not __debug__: raise RuntimeError("Run without -O")
scores=[87.12,87.24,87.56,86.44,87.49]
print(max(scores)-scores[-1],scores[-1]-scores[0])
assert max(scores)==scores[2]>scores[-1]>scores[0]
