# 2026.findings-emnlp.1013 | PDF pp. 1/5
# https://aclanthology.org/2026.findings-emnlp.1013.pdf
if not __debug__: raise RuntimeError("Run without -O")
for m,p,v in [(4,.068,.93),(12,.203,2.54)]:
    print(m*p,v)
    assert m*(p+.0005)<v-.005
