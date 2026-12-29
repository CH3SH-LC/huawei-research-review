# 2026.emnlp-industry.101 | PDF pp. 5/10
# https://aclanthology.org/2026.emnlp-industry.101.pdf
if not __debug__: raise RuntimeError("Run without -O")
buckets=[3,1]
n=2
assert sum(buckets)%n==0
for size in buckets:
    a=0
    trace=[]
    while a<size:
        for _ in range(n):
            trace.append(a)
            a+=1
    print(size,trace)
    assert max(trace)==size
