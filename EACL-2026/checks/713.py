# 2026.findings-eacl.236 | PDF pp. 1/5/6/7
# https://aclanthology.org/2026.findings-eacl.236.pdf
if not __debug__: raise RuntimeError("Run without -O")
import sys,json,collections
weights=(925,464,145)
if len(sys.argv)>1:
    with open(sys.argv[1],encoding="utf-8-sig") as f:
        counts=collections.Counter(x["difficulty"] for x in json.load(f))
    assert tuple(counts[k] for k in ("simple","moderate","challenging"))==weights and sum(counts.values())==1534
rows=[
(54.27,34.56,26.90,45.70),(67.46,42.55,35.17,56.84),(58.70,36.72,33.79,51.11),
(59.03,42.67,37.93,52.09),(68.65,49.57,45.52,60.69),(63.46,44.92,43.45,57.86),
(61.43,38.61,41.18,53.80),(71.46,52.59,51.03,63.82),(62.35,45.17,49.41,56.80),
(43.14,27.59,25.52,37.13),(56.86,35.78,35.17,48.44),(47.35,29.96,26.9,40.16)]
delta=[a-b for a,b in zip(rows[5],rows[3])]
assert delta[-1]>max(delta[:-1])+.02
totals=[sum(a*b for a,b in zip(r,weights))/1534 for r in rows]
print(delta,totals)
assert sum(abs(r[-1]-x)>.010001 for r,x in zip(rows,totals))==7
for i in [0,3]:
    full,ideal,retrieved=totals[i:i+3]
    gap=100*(retrieved-full)/(ideal-full)
    print(gap)
    assert round(gap)==(36 if i==0 else 45)
