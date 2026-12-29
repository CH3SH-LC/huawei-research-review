# 2026.findings-acl.241 | PDF pp. 8/9
# https://aclanthology.org/2026.findings-acl.241.pdf
if not __debug__: raise RuntimeError("Run without -O")
for a,b in [(26.469,29.947),(52,47.66)]:
    print(b-a,100*(b/a-1))
    assert abs(b/a-1)>.045
