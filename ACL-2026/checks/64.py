# 2026.acl-long.1133 | PDF pp. 7
# https://aclanthology.org/2026.acl-long.1133.pdf
if not __debug__: raise RuntimeError("Run without -O")
a=[87.25,86.18,85.33,85.27,85.2,84.32,83.01,82.82,80.68,79.08]
b=[80.49,78.83,76.43,75.11,74.91,79.15,78.81,76.12,75.27,74.51]
g=[100*(x/y-1) for x,y in zip(a,b)]
print(g)
assert min(g)>0 and sum(x<11 for x in g)==7
