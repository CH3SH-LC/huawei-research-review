# 2026.emnlp-main.2552 | PDF pp. 17
# https://aclanthology.org/2026.emnlp-main.2552.pdf
if not __debug__: raise RuntimeError("Run without -O")
g=[round(y-x,2) for x,y in [(90.77,91.48),(91.33,92.17),(92.45,93.34),(92.63,93.37)]]
print(g)
assert max(g)-.01>.865 and min(g)>0
