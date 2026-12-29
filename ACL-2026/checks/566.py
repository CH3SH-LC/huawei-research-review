# 2026.findings-acl.220 | PDF pp. 5/14
# https://aclanthology.org/2026.findings-acl.220.pdf
if not __debug__: raise RuntimeError("Run without -O")
rows=[[25.21,20.58,28.56,24.49,26.27,25.19],[30.50,36.15,33.81,31.38,32.38,33.10],[66.39,77.49,65.48,68.32,67.73,67.10]]
x=[round(a-b+c,2) for a,b,c in zip(*rows)]
print(x)
assert min(x[:-1])-x[-1]>.03
