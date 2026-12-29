# 2026.findings-acl.1229 | PDF pp. 1/9/18
# https://aclanthology.org/2026.findings-acl.1229.pdf
if not __debug__: raise RuntimeError("Run without -O")
a,b=46.7/(120+.62*50),45.6/(100+.62*70)
print(a,b,100*(b/a-1))
assert b>a and 1.42<1.46
assert 45.55/143.4>46.75/151
