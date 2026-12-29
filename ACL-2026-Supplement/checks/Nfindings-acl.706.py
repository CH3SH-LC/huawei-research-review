# 2026.findings-acl.706 | PDF pp. 5/6/9/14
# https://aclanthology.org/2026.findings-acl.706.pdf
if not __debug__: raise RuntimeError("Run without -O")
from statistics import mean
for row,value in [([92.1,83.6,36.4,42.5,30.,70.,48.2],50.7),([88.6,76.6,32.,41.2,13.3,57.5,38.3],49.8)]:
    print(mean(row),value)
    assert abs(mean(row)-value)>.1
assert all(k/8<=int(k>0) for k in range(9))
assert 8.8>5.0+.1
