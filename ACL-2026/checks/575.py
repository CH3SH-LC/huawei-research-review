# 2026.findings-acl.1813 | PDF pp. 5/6
# https://aclanthology.org/2026.findings-acl.1813.pdf
if not __debug__: raise RuntimeError("Run without -O")
t,a,b,f=10,36,47,7
print(b/(t+a+b+f),b/(t+a+b))
assert b<50 and t+a+b+f==100
