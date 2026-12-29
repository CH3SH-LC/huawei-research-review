# 2026.emnlp-main.38 | PDF pp. 6
# https://aclanthology.org/2026.emnlp-main.38.pdf
if not __debug__: raise RuntimeError("Run without -O")
from statistics import mean
a=[94,78.1,69,76.3,54.2,78.7,30.4,77.7,45.9]
b=[93.7,76.9,63,76,47.9,67.2,30,66.5,36.5]
print(mean(a),mean(a[:-1]),mean(b),mean(a)-mean(b))
assert abs(mean(a)-69.8)>.1 and round(mean(a[:-1]),1)==69.8
