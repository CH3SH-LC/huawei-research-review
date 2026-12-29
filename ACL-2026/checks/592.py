# 2026.findings-acl.1944 | PDF pp. 3/4/5/6
# https://aclanthology.org/2026.findings-acl.1944.pdf
if not __debug__: raise RuntimeError("Run without -O")
from math import log
from statistics import mean
h=lambda p:-p*log(p)
for a,b in [(.20,.19),(.10,.095)]:
    assert a>b>(1-a-b)/14
for x in [.20,.19]:
    reward=-(h(x/2)-h(x))
    print(reward)
    assert reward>0
v=[mean(row) for row in [[48.33,45,86.40,18.75,30.14],[50.41,42.49,86.4,19.12,38.54],[49.79,42.71,87.20,19.49,37.95],[51.04,46.25,87,19.49,39.14]]]
print(v)
assert v[0]<min(v[1:3])<=max(v[1:3])<47.52<v[3]
