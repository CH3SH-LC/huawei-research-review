# 2026.findings-emnlp.391 | PDF pp. 16/25/26/27
# https://aclanthology.org/2026.findings-emnlp.391.pdf
if not __debug__: raise RuntimeError("Run without -O")
rows=[[266,222,0,230,258,0,114,110,264],[232,250,6,330,154,4,141,33,314],[228,255,5,286,151,51,140,40,308]]
for a,b,c,d,e,f,g,h,i in rows:
    x=a-b+d-e
    print(x,2*(g-h),abs(x-2*(g-h)),c+f)
    assert a+b+c==d+e+f==g+h+i and abs(x-2*(g-h))>c+f and x>c+f
