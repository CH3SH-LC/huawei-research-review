# 2026.emnlp-main.2554 | PDF pp. 8/9
# https://aclanthology.org/2026.emnlp-main.2554.pdf
if not __debug__: raise RuntimeError("Run without -O")
x=[95.,94.9,94.6,95.3]
print(min(x),max(x),max(x)-min(x))
assert min(x)<94.9 and round(max(x)-min(x),1)==.7
