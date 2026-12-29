# 2026.emnlp-main.1852 | PDF pp. 7
# https://aclanthology.org/2026.emnlp-main.1852.pdf
if not __debug__: raise RuntimeError("Run without -O")
for s,q,c in [(31.78,31.81,31.57),(41.91,41.75,42.67)]:
    print(s-q,s-c)
    assert min(q,c)<s<max(q,c)
