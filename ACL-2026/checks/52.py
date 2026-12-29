# 2026.acl-long.1528 | PDF pp. 4/20
# https://aclanthology.org/2026.acl-long.1528.pdf
if not __debug__: raise RuntimeError("Run without -O")
# Step, ceiling, SFT, plasticity
for step,a,s,p in [(0,77.3,46.7,25.3),(62,77,68.6,8.7),(186,76.5,72.9,4),(248,76.4,74.1,2.5),(310,75.9,73.1,3.3)]:
    print(step, round(a-s,2), p)
    assert abs(a-s-p)>0.15
