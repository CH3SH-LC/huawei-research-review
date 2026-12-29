# 2026.findings-acl.363 | PDF pp. 1/2/6/8
# https://aclanthology.org/2026.findings-acl.363.pdf
if not __debug__: raise RuntimeError("Run without -O")
v=[round(100*(66.6/x-1),1) for x in [60.1,62.3]]
p=[62.5,50,62.5,61.1,68.8,66.7,62.5,72.2]
print(v,[x for x in p if x>70])
assert v==[10.8,6.9] and sum(x>70 for x in p)==1
