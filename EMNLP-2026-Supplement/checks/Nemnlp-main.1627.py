# 2026.emnlp-main.1627 | PDF pp. 5/6/7/12/13/14
# https://aclanthology.org/2026.emnlp-main.1627.pdf
if not __debug__: raise RuntimeError("Run without -O")
# Table 2, top to bottom within each setting, scaled by 10,000
normal=[8415,8908,6268,8556,4225,3415,7606,8627]
long=[8627,8592,7606,8592,5000,3838,5106,9085]
academic=[6685,7697,3989,5730,4775,3315,5562,8034,6854,7809,3820,5281,3539,4663,6517,6854]
def fits(rate,n):
    r=rate*n%10000
    return 2*min(r,10000-r)<=n
assert [v for v in normal+long if fits(v,290)]==[5000]
assert all(fits(v,178) for v in academic)
for values in (normal,long):
    d=[n for n in range(1,291) if all(fits(v,n) for v in values)]
    print(d,[round(v*d[0]/10000) for v in values])
    assert d==[284]
