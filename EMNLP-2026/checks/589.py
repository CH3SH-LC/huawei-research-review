# 2026.findings-emnlp.2164 | PDF pp. 7
# https://aclanthology.org/2026.findings-emnlp.2164.pdf
if not __debug__: raise RuntimeError("Run without -O")
for a,b in zip([62.2,74.6,39.4,54.0],[70.4,80.0,46.0,68.7]):
    print(b-a)
    assert b>a
