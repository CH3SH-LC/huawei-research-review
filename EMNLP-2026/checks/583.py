# 2026.findings-emnlp.2227 | PDF pp. 6/8/9
# https://aclanthology.org/2026.findings-emnlp.2227.pdf
if not __debug__: raise RuntimeError("Run without -O")
changes=[round(b-a,2) for a,b in [(4.01,4.35),(4.76,4.70),(4.86,4.73)]]
print(changes)
assert changes==[.34,-.06,-.13]
