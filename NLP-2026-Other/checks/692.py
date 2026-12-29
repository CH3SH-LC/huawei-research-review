# 2026.iwslt-1.11 | PDF pp. 4
# https://aclanthology.org/2026.iwslt-1.11.pdf
if not __debug__: raise RuntimeError("Run without -O")
ids=[3,6,12,14,23,67,193,289,290,293,809,810]
zh=[.6405,.6470,.6197,.4236,.6143,.6488,.7052,.5317,.4430,.5721,.5389,.6359]
fr=[.6242,.5579,.5985,.5082,.7173,.5496,.6674,.6695,.4420,.5297,.4758,.6335]
for seq,worst in [(zh,14),(fr,290)]:
    ranks=sorted(zip(seq,ids))
    print(ranks[:2])
    assert ranks[0][1]==worst and sum(x>.5 for x in seq)>len(seq)/2
