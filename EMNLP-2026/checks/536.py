# 2026.emnlp-main.113 | PDF pp. 1/8/14
# https://aclanthology.org/2026.emnlp-main.113.pdf
if not __debug__: raise RuntimeError("Run without -O")
# Page points for 50 and 450 ms grid lines, then Vanilla and Ours marker centres.
def millis(x):
    return 50+(x-425.885)*400/(516.541-425.885)
v,o=millis(512.076),millis(475.519)
print(v,o,v/o,64.39-62.44)
assert 1.59<v/o<1.61 and 64.39>62.44
