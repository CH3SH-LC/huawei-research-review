# 2026.acl-long.1877 | PDF pp. 20
# https://aclanthology.org/2026.acl-long.1877.pdf
if not __debug__: raise RuntimeError("Run without -O")
g=[round(a-b,1) for a,b in [(78.3,57.1),(58,47.1),(30.3,19.7),(90.3,79.5),(72.7,68.7),(42.5,20.7),(94,87.9),(83.6,73.9),(47.2,41.1),(86.3,67.2),(50.2,36.8),(26.9,15.7)]]
print(g,100*g[7]/83.6)
assert min(g)==g[4]==4 and max(g)==g[5]==21.8
