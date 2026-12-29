# 2026.findings-acl.58 | PDF pp. 5/6/7/13/15
# https://aclanthology.org/2026.findings-acl.58.pdf
if not __debug__: raise RuntimeError("Run without -O")
similarity=.4
prediction=True
sentence="matched"
paper=prediction and similarity>=.5
released=prediction and sentence is not None
print(paper,released)
assert not paper and released
def feasible(n,acc,f1):
    return [(err,tp) for err in range(1,n+1) if abs(100*(1-err/n)-acc)<=.00500001
            for tp in range(n-err+1) if abs(200*tp/(2*tp+err)-f1)<=.00500001]
a,b=feasible(201,82.09,84.08),feasible(206,80.58,83.05)
print(a,b)
assert not a and b==[(40,98)]
