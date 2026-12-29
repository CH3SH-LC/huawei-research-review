# 2026.findings-emnlp.1097 | PDF pp. 3/7/16/17
# https://aclanthology.org/2026.findings-emnlp.1097.pdf
if not __debug__: raise RuntimeError("Run without -O")
from math import log
def kl(p,q):return p*log(p/q)+(1-p)*log((1-p)/(1-q))
print(kl(.75,.5),kl(.75,1/16),.0071/.0029)
assert .5**16>0 and kl(.75,.5)<kl(.75,1/16)
assert .00705/.00295>2.35
