# 2026.emnlp-main.671 | PDF pp. 6
# https://aclanthology.org/2026.emnlp-main.671.pdf
if not __debug__: raise RuntimeError("Run without -O")
def f(p,r):
    return 2*p*r/(p+r)
print(f(.1959,.5045),f(.19595,.50455),f(.3325,.5318))
assert f(.19595,.50455)<.2823<.31195 and round(f(.3325,.5318),4)==.4092
