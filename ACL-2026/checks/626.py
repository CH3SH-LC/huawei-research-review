# 2026.findings-acl.2004 | PDF pp. 19
# https://aclanthology.org/2026.findings-acl.2004.pdf
if not __debug__: raise RuntimeError("Run without -O")
n=[j for j in range(151) if abs(j/150*100-67.3)<=.05]
upper=(3*n[0]+150-n[0])/450
print(n,upper)
assert n==[101] and upper<.8415
