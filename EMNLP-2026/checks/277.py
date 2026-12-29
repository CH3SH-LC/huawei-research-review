# 2026.emnlp-main.2311 | PDF pp. 5/6/8/15
# https://aclanthology.org/2026.emnlp-main.2311.pdf
if not __debug__: raise RuntimeError("Run without -O")
a=(.28+.28+.19)/3
g=[50.9/37.5,77.5/51.5,70/49.5]
print(a,g)
assert a-.23>.01 and max(g)<1.73
