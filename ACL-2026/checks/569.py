# 2026.findings-acl.1954 | PDF pp. 6/7
# https://aclanthology.org/2026.findings-acl.1954.pdf
if not __debug__: raise RuntimeError("Run without -O")
for score,d in [(4.71,.44),(4.38,.30)]:
    print(score-4.93,d)
    assert (score-4.93)*d<0
