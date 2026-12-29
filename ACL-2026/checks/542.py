# 2026.acl-industry.57 | PDF pp. 2/3/11
# https://aclanthology.org/2026.acl-industry.57.pdf
if not __debug__: raise RuntimeError("Run without -O")
from fractions import Fraction as F
values={F(1)}
for e in range(1,16):
    bits=3 if e<=3 else 2 if e<=7 else 1
    values.update(F(2**bits+k,2**(e+bits)) for k in range(2**bits))
n=2*len(values)+1
print(n)
assert n==115>113>101
