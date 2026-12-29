# 2026.acl-long.1854 | PDF pp. 16
# https://aclanthology.org/2026.acl-long.1854.pdf
if not __debug__: raise RuntimeError("Run without -O")
x=sum([53.84,80.26,77.27,80.03,71.82])/5
print(x,100*x/73.8)
assert 100*(x-.005)/73.805>97.955 and round(100*x/73.8,2)==98.43
