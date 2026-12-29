# 2026.findings-emnlp.2255 | PDF pp. 7/12
# https://aclanthology.org/2026.findings-emnlp.2255.pdf
if not __debug__: raise RuntimeError("Run without -O")
a=[.008,.006,.002,.005]
avg=lambda x:sum(v*w for v,w in zip(x,[85,97,53,21]))/256
print(avg(a),avg([.024,0,0,0]))
assert max(a)+.0005<.01165 and avg(a)<avg([.024,0,0,0])
