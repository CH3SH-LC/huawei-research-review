# 2026.findings-acl.906 | PDF pp. 1/7/8/16
# https://aclanthology.org/2026.findings-acl.906.pdf
if not __debug__: raise RuntimeError("Run without -O")
ratios=[round(v/40.3,2) for v in [61.1,80.3,92.6]]
print(ratios)
assert ratios==[1.52,1.99,2.30]
