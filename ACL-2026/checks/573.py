# 2026.findings-acl.263 | PDF pp. 6/7/8
# https://aclanthology.org/2026.findings-acl.263.pdf
if not __debug__: raise RuntimeError("Run without -O")
f=[(.61,.32),(1.62,1.52),(.70,.40),(1.03,.53)]
m=[(.64,.85),(.54,.64),(.58,.92),(.65,2.03)]
p=[90,89.5,89.8,91,93,91.5,89,90.7]
print([b-a for a,b in f+m],[x for x in p if x<90])
assert all(a>b for a,b in f) and all(a<b for a,b in m) and sum(x<90 for x in p)==3
