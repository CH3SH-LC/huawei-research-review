# 2026.acl-industry.83 | PDF pp. 8/9
# https://aclanthology.org/2026.acl-industry.83.pdf
if not __debug__: raise RuntimeError("Run without -O")
T=list(range(1,7))
index=0
trace=[]
for _ in range(3):
    a,b=4*index,4*(index+1)
    if b<len(T):
        trace.append(T[a:b])
        index+=1
    else:
        trace.append([])
        index=0
print(trace)
assert trace==[[1,2,3,4],[],[1,2,3,4]]
