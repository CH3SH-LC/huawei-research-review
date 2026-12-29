# 2026.emnlp-main.2056 | PDF pp. 4
# https://aclanthology.org/2026.emnlp-main.2056.pdf
if not __debug__: raise RuntimeError("Run without -O")
# Thousandths for exact rounding bounds.
n=[10000,600,600]
for row,total,step in [([4870,4900,4380],4690,-5),([7120,6340,6660],7070,5)]:
    a=sum(k*(x+step) for k,x in zip(n,row))
    b=sum(n)*(total-step)
    print(a/1000,b/1000,abs(a-b)/1000)
    assert (a-b)*step<0
