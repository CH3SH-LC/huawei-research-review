# 2026.findings-acl.712 | PDF pp. 7
# https://aclanthology.org/2026.findings-acl.712.pdf
if not __debug__: raise RuntimeError("Run without -O")
for a,b,d in [(47.699,53.439,5.740),(49.123,55.319,6.196),(45.813,56.725,7.902)]:
    print(round(b-a,3),d,round(b-a-d,3))
assert round(56.725-45.813-7.902,3)==3.010
