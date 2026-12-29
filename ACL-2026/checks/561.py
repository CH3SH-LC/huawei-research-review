# 2026.findings-acl.1423 | PDF pp. 6/7/12
# https://aclanthology.org/2026.findings-acl.1423.pdf
if not __debug__: raise RuntimeError("Run without -O")
e=1-.97545
upper=1/(1+e)
print(upper)
assert upper<.97875
