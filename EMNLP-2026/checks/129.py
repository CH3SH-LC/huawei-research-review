# 2026.emnlp-main.2079 | PDF pp. 7
# https://aclanthology.org/2026.emnlp-main.2079.pdf
if not __debug__: raise RuntimeError("Run without -O")
from statistics import mean
a,b,c=map(mean,[[62.2,74,41.4,60.1,57.1,62.9,34.3,35.4],[62,74,42.3,60.2,57.8,63,34,36.8],[62.1,74.5,42,60.1,57.9,62.7,35.5,35.2]])
print(a,b,c,b-a)
assert abs(a-50.5)>.1 and round(b-a,2)==.34 and abs(b-c)<.1
