# 2026.findings-emnlp.2246 | PDF pp. 7/8
# https://aclanthology.org/2026.findings-emnlp.2246.pdf
if not __debug__: raise RuntimeError("Run without -O")
scores=[(100,96),(90,98.4)]
print(scores)
assert all(b<100 for a,b in scores)
