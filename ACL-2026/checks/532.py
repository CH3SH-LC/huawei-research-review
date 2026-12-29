# 2026.findings-acl.1412 | PDF pp. 7/8
# https://aclanthology.org/2026.findings-acl.1412.pdf
if not __debug__: raise RuntimeError("Run without -O")
from statistics import mean
small=mean([88.6,73,31.2,62.1,39.1,45.9,21.2,62.8])
large=mean([88.2,73.4,31.6,61.2,37.9,45.6,30,67.2])
cluster=mean([88.5,71.8,31.2,62.3,39,45.8,23.3,60.3])
print(small,large,large-small,cluster)
assert small-52.4>.1 and cluster-52.5>.1 and large>small
