# 2026.findings-acl.77 | PDF pp. 5/6/16
# https://aclanthology.org/2026.findings-acl.77.pdf
if not __debug__: raise RuntimeError("Run without -O")
seen="""0.2500 0.7173 0.7286 0.5286 0.4357
0.2214 0.5643 0.5714 0.4429 0.4071
0.5000 0.8286 0.7687 0.6643 0.7643
0.5429 0.8500 0.8357 0.86766 0.8429"""
unseen="""0.1866 0.7537 0.7164 0.5448 0.4030
0.2090 0.5448 0.5299 0.5522 0.3881
0.5224 0.8284 0.7388 0.6940 0.7836
0.5896 0.8881 0.7985 0.7230 0.8284"""
def fit(v,n):
    scale=10**len(v.split(".")[1])
    a=int(v.split(".")[1])
    return any(2*abs(scale*k-a*n)<=n for k in range(n+1))
for text,n,alt,expect in [(seen,194,140,(1,17)),(unseen,211,134,(0,19))]:
    values=tuple(sum(fit(v,m) for v in text.split()) for m in [n,alt])
    print(values)
    assert values==expect
