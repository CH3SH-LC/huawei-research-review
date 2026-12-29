# 2026.acl-long.1204 | PDF pp. 3/4/12
# https://aclanthology.org/2026.acl-long.1204.pdf
if not __debug__: raise RuntimeError("Run without -O")
print(100*23.4/6.9,100*(23.4-6.9)/6.9)
assert round(100*(23.4-6.9)/6.9)==239
assert all(x<y for x,y in [(91.88,92.10),(73.2,74.54),(5.972,5.995)])
assert all(x>y for x,y in [(95.6,95.44),(80.23,78.02),(6.392,6.116)])
