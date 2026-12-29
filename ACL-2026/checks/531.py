# 2026.findings-acl.877 | PDF pp. 6/7
# https://aclanthology.org/2026.findings-acl.877.pdf
if not __debug__: raise RuntimeError("Run without -O")
def pct(x,y): return 100*(1-y/x)
rows=[(177,161,1275,1210),(381,335,2835,2579),(432,371,2185,1970),(382,360,2058,1837)]
times=[([241,120,318,129,78],[177,119,316,126,71]),([389,373,624,278,241],[323,328,653,206,165]),([469,422,804,265,200],[406,360,650,259,184]),([425,368,636,281,201],[393,320,666,236,186])]
for (x,y,a,b),(u,v) in zip(rows,times):
    print(pct(x,y),pct(a,b),pct(sum(u),sum(v)))
    assert 0<pct(x,y)<15 and 0<pct(sum(u),sum(v))<15 and a>b
