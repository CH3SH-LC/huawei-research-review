# 2026.findings-emnlp.1938 | PDF pp. 5/6/7
# https://aclanthology.org/2026.findings-emnlp.1938.pdf
if not __debug__: raise RuntimeError("Run without -O")
# Each block contains Base, SFT and OTR. Exclude the two average columns.
blocks=[
[[35.40,50.30,6,19.28,33.90],[57.60,48.20,7.23,18.67,36.15],[59.30,49.90,7.88,19.22,36.20]],
[[48.80,64,6.88,23.93,42.31],[68.50,58.10,10.44,26.25,51.24],[69,59.20,11.28,26.32,51.22]],
[[56.70,62.40,8.19,28.56,53.35],[70.20,60.90,9.27,28.11,53.86],[74,62.90,9.71,29.03,55.96]],
[[61.60,63.50,9.91,32.53,59.57],[76,65.40,10.40,29.03,53.82],[77.70,66.50,10.02,30.49,56.87]],
[[37.80,54.20,.49,12.14,16.14],[54.20,51,2.72,17.30,36.10],[55.50,55.80,3.43,17.94,37.39]]]
for i,expected in [(1,[2,1,2,2,1]),(2,[2,1,0,2,0])]:
    counts=[sum(v<b for v,b in zip(g[i],g[0])) for g in blocks]
    print(counts,sum(counts))
    assert counts==expected
