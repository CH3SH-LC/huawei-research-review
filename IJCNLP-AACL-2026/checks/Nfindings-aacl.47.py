# 2026.findings-aacl.47 | PDF pp. 4/5
# https://aclanthology.org/2026.findings-aacl.47.pdf
if not __debug__: raise RuntimeError("Run without -O")
n=218+132
def counts(basis_points):
    return [k for k in range(n+1) if 2*abs(10000*k-basis_points*n)<=n]
results=[counts(a) for a in (5069,6921,7036,8034,8107,8543)]
print(results,counts(5179))
assert results==[[],[],[],[],[],[299]]
assert not counts(5179)
assert counts(8286)==[290] and counts(8486)==[297]
