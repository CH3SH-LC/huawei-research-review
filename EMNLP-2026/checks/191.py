# 2026.emnlp-main.1193 | PDF pp. 7/14/17/18
# https://aclanthology.org/2026.emnlp-main.1193.pdf
if not __debug__: raise RuntimeError("Run without -O")
def hits(n,y):
    return [k for k in range(n+1) if abs(k*100/n-y)<.05]
print(hits(115,84.3),hits(76,82.9),hits(191,83.8),hits(191,84.3))
assert [hits(n,y) for n,y in [(115,84.3),(76,82.9),(191,83.8),(191,84.3)]]==[[97],[63],[160],[161]]
