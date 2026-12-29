# 2026.findings-emnlp.1151 | PDF pp. 8/25
# https://aclanthology.org/2026.findings-emnlp.1151.pdf
if not __debug__: raise RuntimeError("Run without -O")
dpi=[50,70,100,140]
scores=dict(zip(dpi,[63.3,68.4,70.5,71.9]))
print(100*(1-11/17.3),70.5-scores[70])
assert scores[70]<70.5==scores[100]
