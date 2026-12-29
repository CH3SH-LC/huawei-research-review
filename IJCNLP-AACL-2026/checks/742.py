# 2026.aacl-long.46 | PDF pp. 3/5/7
# https://aclanthology.org/2026.aacl-long.46.pdf
if not __debug__: raise RuntimeError("Run without -O")
from math import factorial,fsum
flip=80+81.43-2*74.86
print(flip,68.55-55.88)
assert abs(flip-10.23)>.025 and round(68.55-55.88,2)==12.67
assert abs((65.43+46.33)/2-55.88)<1e-10
# Power series for 2 J1(x) / x
def light(x):
    return fsum((-x*x/4)**n/(factorial(n)*factorial(n+1)) for n in range(30))**2
sample=[light(x) for x in (1,1.5,2,2.5,3)]
print(sample,light(3.8317))
assert sample==sorted(sample,reverse=True) and light(3.8317)<1e-10
