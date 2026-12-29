# 2026.emnlp-main.366 | PDF pp. 4/6/7
# https://aclanthology.org/2026.emnlp-main.366.pdf
if not __debug__: raise RuntimeError("Run without -O")
m,s=791.7,536.1
upper=(m+.05+1+(s+.05)**2/(m-.05))/2
print((m+1+s*s/m)/2,upper)
assert upper<578.75
