# 2026.findings-emnlp.1716 | PDF pp. 8
# https://aclanthology.org/2026.findings-emnlp.1716.pdf
if not __debug__: raise RuntimeError("Run without -O")
for x,y,z in [(34156,2179,38635),(19590,8559,26649)]:
    print(x+y,x+y-z,(.28*x+.83*y)/1e6)
    assert abs(x+y-z)>=1500
