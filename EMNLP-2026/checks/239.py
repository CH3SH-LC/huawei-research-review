# 2026.emnlp-main.329 | PDF pp. 6/7/20
# https://aclanthology.org/2026.emnlp-main.329.pdf
if not __debug__: raise RuntimeError("Run without -O")
pairs=[(74.9,74.3),(65,65.2),(78.4,78.6),(79.1,79.9),(79.8,80)]
print([round(a-b,2) for a,b in pairs])
assert [a>b for a,b in pairs]==[True,False,False,False,False]
