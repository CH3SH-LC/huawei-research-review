# 2026.findings-eacl.351 | PDF pp. 7/9
# https://aclanthology.org/2026.findings-eacl.351.pdf
if not __debug__: raise RuntimeError("Run without -O")
for row in [(.1565,.1369,.2153),(.2372,.2594,.2652),(.1374,.2551),(.2647,.2932)]:
    print(row)
    assert row[-1]>max(row[:-1])
assert .8076>.7801 and .8123>.8119
