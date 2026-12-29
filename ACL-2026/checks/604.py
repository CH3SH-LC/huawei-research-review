# 2026.findings-acl.956 | PDF pp. 7/12/13
# https://aclanthology.org/2026.findings-acl.956.pdf
if not __debug__: raise RuntimeError("Run without -O")
from statistics import mean
a,b=[round(mean(x),3) for x in [[.652,.547,.520,.493],[.660,.591,.570,.543]]]
print(a,b,100*(b-a),100*(b-.485))
assert (a,b)==(.553,.591)
