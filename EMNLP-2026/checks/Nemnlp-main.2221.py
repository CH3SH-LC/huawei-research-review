# 2026.emnlp-main.2221 | PDF pp. 7/8
# https://aclanthology.org/2026.emnlp-main.2221.pdf
if not __debug__: raise RuntimeError("Run without -O")
rows=[[62.50,83.30,64.52,47.83,61.90,23.53,57.27],[82.86,23.08,25.93,12.50,16.00,54.17,41.43],[70.83,38.89,41.94,47.83,38.10,70.59,51.36]]
v=[round(a-2*b+4*c,2) for a,b,c in zip(*rows)]
print(v)
assert min(v[:-1])-v[-1]>.07
