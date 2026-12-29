# 2026.acl-long.1367 | PDF pp. 7/22/23
# https://aclanthology.org/2026.acl-long.1367.pdf
if not __debug__: raise RuntimeError("Run without -O")
x=sum([4.67,4.89,5.05,5.04,5.01,4.66,4.97,4.62,5.18,4.97,5.10,5.22])/12
print(5.05-4.90,x)
assert round(x-4.90,2)==.05 and abs(5.05-4.90-.05)>.015
