# 2026.findings-acl.969 | PDF pp. 6/7/16
# https://aclanthology.org/2026.findings-acl.969.pdf
if not __debug__: raise RuntimeError("Run without -O")
atomic=[14.44,16.26,13.18,15.44,17.83,20.02,22.67,20.71]
print(max(atomic),atomic[-2]-atomic[-1])
assert max(atomic)==atomic[-2]>22.38>atomic[-1] and 10.29>7.84
