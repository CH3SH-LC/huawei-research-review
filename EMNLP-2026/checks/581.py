# 2026.findings-emnlp.1704 | PDF pp. 13/14/16
# https://aclanthology.org/2026.findings-emnlp.1704.pdf
if not __debug__: raise RuntimeError("Run without -O")
bound=lambda n,p:n*(2*p-1)
print(bound(1.15,.85),bound(1.145,.845))
assert bound(1.145,.845)>.79>.5885
