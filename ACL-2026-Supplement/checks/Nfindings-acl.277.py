# 2026.findings-acl.277 | PDF pp. 4/6
# https://aclanthology.org/2026.findings-acl.277.pdf
if not __debug__: raise RuntimeError("Run without -O")
# MBPP+, BCB-Complete Full, BCB-Complete Hard, FullStackBench
for scale,a,b in [(7,[72.2,52,22.3,51.27],[71.7,48.8,20.3,47.95]),(14,[74.3,53.9,24.3,52.52],[72.8,56.7,29.7,55.28]),(32,[75.7,55.4,27.7,53.35],[75.1,58,33.8,56.88])]:
    diff=[round(x-y,2) for x,y in zip(a,b)]
    print(scale,diff)
    assert diff[0]>0 and all((x>0)==(scale==7) for x in diff[1:])
