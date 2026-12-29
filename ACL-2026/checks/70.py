# 2026.acl-long.807 | PDF pp. 7/8
# https://aclanthology.org/2026.acl-long.807.pdf
if not __debug__: raise RuntimeError("Run without -O")
rows=[(.030,.015,.008),(.020,.010,.012),(.059,.090,.090)]
print([a>b>c for a,b,c in rows])
assert sum(a>b>c for a,b,c in rows)==1 and .079<.129<.135
