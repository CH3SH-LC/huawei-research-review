# 2026.findings-emnlp.1313 | PDF pp. 7/18
# https://aclanthology.org/2026.findings-emnlp.1313.pdf
if not __debug__: raise RuntimeError("Run without -O")
for v in (61.5,48.5):
    gap=min(abs(n*100/900-v) for n in range(901))
    print(v,gap)
    assert gap>.05
