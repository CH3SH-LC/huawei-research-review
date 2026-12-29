# 2026.findings-acl.290 | PDF pp. 7/8/9
# https://aclanthology.org/2026.findings-acl.290.pdf
if not __debug__: raise RuntimeError("Run without -O")
refs=[6.3,13.8,6.8,16,13.7,26.2,25.6]
print([100*(31.1/x-1) for x in refs],31.1/1.11)
assert 31.05/1.115>max(refs)+.05
