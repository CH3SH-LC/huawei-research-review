# 2026.acl-long.179 | PDF pp. 5/8
# https://aclanthology.org/2026.acl-long.179.pdf
if not __debug__: raise RuntimeError("Run without -O")
for u,i,n,x in [(20515,44014,637157,99.93),(19412,11924,138444,99.94),(35598,18357,256598,99.96)]:
    print(100*n/(u*i),x)
    assert round(100-100*n/(u*i),2)==x
for o,t,h in [(4263,4296,4295),(3715,3748,3751),(3987,4021,4024),(4072,4105,4108),(4185,4228,4231),(4106,4139,4142),(4209,4246,4248),(3826,3859,3861)]:
    print((min(t,h)-o)/10000)
    assert min(t,h)-o>1
