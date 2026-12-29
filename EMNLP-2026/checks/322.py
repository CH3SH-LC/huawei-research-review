# 2026.emnlp-main.123 | PDF pp. 7/13
# https://aclanthology.org/2026.emnlp-main.123.pdf
if not __debug__: raise RuntimeError("Run without -O")
pairs=[(85,58.53),(86.79,34.25),(96.95,52.61),(73.32,37.59)]
print([x/y for x,y in pairs],316.19/119.06)
assert all(1<(x+.005)/(y-.005)<2.655 for x,y in pairs)
