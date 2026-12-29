# 2026.findings-eacl.140 | PDF pp. 7/8
# https://aclanthology.org/2026.findings-eacl.140.pdf
if not __debug__: raise RuntimeError("Run without -O")
sd=[(2,.3),(1.1,1.2),(1.7,0)]
agreement=[(95.6,98.1),(95.6,92.7),(91.3,74.1)]
assert list(map(sum,agreement))==sorted(map(sum,agreement),reverse=True)
assert all(x>y for x,y in zip(sd[0],sd[2]))
print([min(range(3),key=lambda j:sd[j][k]) for k in (0,1)])
