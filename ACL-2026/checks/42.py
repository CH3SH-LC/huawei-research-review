# 2026.acl-long.1640 | PDF pp. 13/14
# https://aclanthology.org/2026.acl-long.1640.pdf
if not __debug__: raise RuntimeError("Run without -O")
a,b,c=23.43,37.42,38.59
print(100*a/c,100*b/c)
assert round(b-a,2)==13.99 and min(a,b)>1.57
