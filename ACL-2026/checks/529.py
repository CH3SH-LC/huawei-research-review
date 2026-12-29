# 2026.findings-acl.1998 | PDF pp. 7/8
# https://aclanthology.org/2026.findings-acl.1998.pdf
if not __debug__: raise RuntimeError("Run without -O")
p=[1.9e-2,1.0e-6,7.4e-17,3.4e-30]
print(8.44-8.24,p)
assert [v<.01 for v in p]==[False,True,True,True]
