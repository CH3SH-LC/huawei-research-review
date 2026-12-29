# 2026.findings-emnlp.771 | PDF pp. 5/6/12
# https://aclanthology.org/2026.findings-emnlp.771.pdf
if not __debug__: raise RuntimeError("Run without -O")
dfs=lambda n,k:(k-1,n-k)
print(dfs(80,4),dfs(100,5),dfs(100,4))
assert (3,96) not in [dfs(80,4),dfs(100,5)]
