# 2026.acl-long.1114 | PDF pp. 12
# https://aclanthology.org/2026.acl-long.1114.pdf
if not __debug__: raise RuntimeError("Run without -O")
from fractions import Fraction as F
alpha,g=F(3,10),F(9,10)
actual=alpha*(g*1-0)
printed=alpha*(1-0)
print(actual,printed)
assert actual<printed<=alpha
