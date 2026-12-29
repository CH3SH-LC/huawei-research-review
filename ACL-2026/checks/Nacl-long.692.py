# 2026.acl-long.692 | PDF pp. 6/7
# https://aclanthology.org/2026.acl-long.692.pdf
if not __debug__: raise RuntimeError("Run without -O")
pairs=[(90,24.4),(84.7,29),(77.3,26.6)]
print([sum(row)/2 for row in pairs])
assert all(x<90 and x+y<114.4 for x,y in pairs[1:])
