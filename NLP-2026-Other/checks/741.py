# 2026.iwslt-1.10 | PDF pp. 1/3/4/5
# https://aclanthology.org/2026.iwslt-1.10.pdf
if not __debug__: raise RuntimeError("Run without -O")
for name,a,b,c,d in [("Asharq",94.33,98.81,87.65,98.97),("ITV",70.08,87.16,96.25,99.29),("YODAS",75.48,87.60,93.14,99.62)]:
    print(name,round(100-b,2),round(100-d,2))
    assert a<b<100 and c<d<100
