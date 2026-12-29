# 2026.findings-emnlp.1856 | PDF pp. 6/7/8
# https://aclanthology.org/2026.findings-emnlp.1856.pdf
if not __debug__: raise RuntimeError("Run without -O")
from statistics import mean
a=[37,31.25,131.32,27.98,31.06,46.42,34.05,29.80,34.56,18.18]
b=[51.35,77.42,92.18,35.78,17.11,72.88,60.14,32.46,56.74,46.36]
print(mean(a),mean(b),mean(a+b))
assert 29.52>max(29.19,27.49) and 18.42<18.48
assert abs(mean(a)-41.56)>.01 and abs(mean(a+b)-47.9)>.055
