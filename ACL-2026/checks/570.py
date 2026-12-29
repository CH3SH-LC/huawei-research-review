# 2026.findings-acl.1766 | PDF pp. 8/12
# https://aclanthology.org/2026.findings-acl.1766.pdf
if not __debug__: raise RuntimeError("Run without -O")
diff=[a-b for a,b in zip([24.73,11.83,12.90],[18.28,13.98,13.98])]
print(diff)
assert diff[0]>0>max(diff[1:])
