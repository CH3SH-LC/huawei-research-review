# 2026.trustnlp-main.16 | PDF pp. 6
# https://aclanthology.org/2026.trustnlp-main.16.pdf
if not __debug__: raise RuntimeError("Run without -O")
rates=[98,96.4,92.8,86.5]
matches=[[k for k in range(251) if abs(k*100/250-r)<.050001] for r in rates]
print(matches)
assert matches==[[245],[241],[232],[]]
