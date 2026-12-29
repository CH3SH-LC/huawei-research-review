# 2026.findings-acl.1410 | PDF pp. 5/6
# https://aclanthology.org/2026.findings-acl.1410.pdf
if not __debug__: raise RuntimeError("Run without -O")
from statistics import mean
x=[90.1,74.6,30.9,68.3,38.5,14.2,15,55.9]
print(mean(x[:2]),mean(x),mean(x)-47.4,48.7-47.4)
assert 83.3-mean(x[:2])>.1 and 48.7-mean(x)>.1
