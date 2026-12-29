# 2026.acl-long.1529 | PDF pp. 9
# https://aclanthology.org/2026.acl-long.1529.pdf
if not __debug__: raise RuntimeError("Run without -O")
s=0.000935
print(0.0008/0.8555,32/(1+31*s))
def interval(n,y):
    return [(n/(y+e)-1)/(n-1) for e in (.005,-.005)]
a,b=interval(8,7.88),interval(32,29.85)
print(a,b)
assert a[1]<b[0] and round(32/(1+31*s),2)==31.1
